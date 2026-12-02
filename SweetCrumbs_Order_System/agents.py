
import logging
from typing import Literal, Optional

from pydantic import BaseModel, Field
from langchain.agents import create_agent
from langgraph.types import interrupt

from tools import llm, MENU, get_price, is_open, search_faq, save_order

log = logging.getLogger("team")


# -------------------- ORDER MODELS --------------------

class Order(BaseModel):
    name: str = Field(description="Customer's first name")
    item: Literal["plum cake", "chocolate cake", "cupcake"] = Field(
        description="Menu item"
    )
    qty: int = Field(description="How many", ge=1)
    date: str = Field(description="Pickup date as the customer said it")
    eggless: bool = Field(
        description="True if the customer asked for eggless, otherwise false"
    )


class OrderCheck(BaseModel):
    complete: bool = Field(
        description="True only if name, item, quantity and pickup date are ALL given"
    )
    order: Optional[Order] = Field(
        default=None,
        description="Fill only when complete is true"
    )


# -------------------- SALES AGENT --------------------

SALES_PROMPT = """You are Sales & Support for Sweet Crumbs Home Bakery.

Your responsibilities:
- Greet customers politely.
- Answer questions about prices using get_price.
- Check opening hours using is_open.
- Answer bakery policy questions using search_faq.
- Never guess prices, opening hours or bakery policies.
- If a customer wants to order, collect:
  customer name, cake item, quantity, pickup date and eggless preference.
- Ask for any missing order details.
- When an order is complete, tell the customer the total
  and explain that the owner must approve it.

Keep responses simple, friendly and under 60 words.
"""

sales_agent = create_agent(
    model=llm,
    tools=[get_price, is_open, search_faq],
    system_prompt=SALES_PROMPT
)

checker = llm.with_structured_output(OrderCheck)


def sales(state: dict) -> dict:
    message = state["message"]

    # Generate the response for the customer
    result = sales_agent.invoke({
        "messages": [
            {"role": "user", "content": message}
        ]
    })

    update = {
        "reply": result["messages"][-1].content,
        "done": state.get("done", []) + ["sales"]
    }

    # Check whether the message looks like an order request
    order_keywords = [
        "book",
        "order",
        "place an order",
        "reserve",
        "buy",
        "i want",
        "i need",
        "i'd like",
        "i would like",
        "can i get"
    ]

    is_order_request = any(
        word in message.lower() for word in order_keywords
    )

    # Extract order details only for order-related messages
    if is_order_request:
        check = checker.invoke(message)

        if check.complete and check.order:
            o = check.order.model_dump()

            o["total"] = MENU[o["item"]] * o["qty"]

            update["order"] = o

            update["reply"] = (
                f"Thank you, {o['name']}! Your order is "
                f"{o['qty']} {o['item']}(s). "
                f"Total: Rs {o['total']}. "
                "The owner will confirm your order shortly."
            )

    log.info("sales: order=%s", update.get("order"))

    return update


# -------------------- MARKETING AGENT --------------------

def marketing(state: dict) -> dict:
    post = llm.invoke([
        (
            "system",
            "You write short, warm Instagram posts for Sweet Crumbs Home Bakery. "
            "Keep posts under 40 words. Never invent prices or offers "
            "the owner did not provide."
        ),
        ("human", state["message"])
    ]).content

    log.info("marketing: draft post written")

    return {
        "post": post,
        "reply": "Draft post for you to review:\n" + post,
        "done": state.get("done", []) + ["marketing"]
    }


# -------------------- OWNER APPROVAL --------------------

def owner_approval(state: dict) -> dict:
    decision = interrupt({
        "question": "Approve this order?",
        "order": state["order"]
    })

    approved = str(decision).strip().lower() in ("yes", "y")

    log.info("owner_approval: approved=%s", approved)

    return {"approved": approved}


# -------------------- OPERATIONS AGENT --------------------

def operations(state: dict) -> dict:
    o = state["order"]

    # Save the approved order
    save_order(o)

    invoice = (
        f"INVOICE - Sweet Crumbs Home Bakery\n"
        f"{o['name']} - {o['qty']} x {o['item']}"
        f"{' (eggless)' if o['eggless'] else ''}\n"
        f"Pickup date: {o['date']}\n"
        f"Total: Rs {o['total']}"
    )

    log.info("operations: saved and invoiced Rs %s", o["total"])

    return {
        "invoice": invoice,
        "reply": f"Confirmed, {o['name']}!\n{invoice}",
        "done": state.get("done", []) + ["operations"]
    }


# -------------------- DECLINE ORDER --------------------

def decline(state: dict) -> dict:
    log.info("decline: owner said no")

    return {
        "reply": (
            "Sorry, we can't confirm this order right now. "
            "The owner will contact you shortly."
        )
    }
