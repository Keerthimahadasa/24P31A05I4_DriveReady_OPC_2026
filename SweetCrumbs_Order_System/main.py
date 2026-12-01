
import json
from typing import TypedDict, Optional

from pydantic import BaseModel, Field

from langgraph.graph import StateGraph, START, END
from langgraph.types import interrupt, Command
from langgraph.checkpoint.memory import InMemorySaver


# --------------------------------
# 1. PYDANTIC HANDOFF MODEL
# --------------------------------

class OrderHandoff(BaseModel):

    customer_name: str
    cake_name: str
    quantity: int = Field(gt=0)
    eggless: bool
    delivery_date: str
    customer_phone: Optional[str] = None


# --------------------------------
# 2. GRAPH STATE
# --------------------------------

class BakeryState(TypedDict):

    order: dict
    approved: Optional[bool]
    status: str


# --------------------------------
# 3. HELPER FUNCTION
# --------------------------------

def write_order(order):

    with open("orders.jsonl", "a", encoding="utf-8") as file:

        file.write(
            json.dumps(order) + "\n"
        )


# --------------------------------
# 4. NODE 1: RECEIVE ORDER
# --------------------------------

def receive_order(state: BakeryState):

    print("\nOrder received by Order Manager.")

    order = OrderHandoff.model_validate(
        state["order"]
    )

    print("Customer:", order.customer_name)
    print("Cake:", order.cake_name)
    print("Quantity:", order.quantity)
    print("Eggless:", order.eggless)
    print("Date:", order.delivery_date)

    return {
        "order": order.model_dump(),
        "status": "Received"
    }


# --------------------------------
# 5. NODE 2: APPROVAL
# --------------------------------

def approval(state: BakeryState):

    print("\nWaiting for human approval...")

    decision = interrupt({
        "message": "Do you approve this order?",
        "order": state["order"]
    })

    return {
        "approved": decision
    }


# --------------------------------
# 6. NODE 3: SAVE ORDER
# --------------------------------

def save_order(state: BakeryState):

    write_order(state["order"])

    print("\nOrder successfully saved!")

    return {
        "status": "Approved and Saved"
    }


# --------------------------------
# 7. NODE 4: REJECT ORDER
# --------------------------------

def reject_order(state: BakeryState):

    print("\nOrder rejected.")

    return {
        "status": "Rejected"
    }


# --------------------------------
# 8. ROUTING FUNCTION
# --------------------------------

def check_approval(state: BakeryState):

    if state["approved"] is True:
        return "save_order"

    return "reject_order"


# --------------------------------
# 9. BUILD THE GRAPH
# --------------------------------

builder = StateGraph(BakeryState)

builder.add_node("receive_order", receive_order)
builder.add_node("approval", approval)
builder.add_node("save_order", save_order)
builder.add_node("reject_order", reject_order)

builder.add_edge(START, "receive_order")

builder.add_edge("receive_order", "approval")

builder.add_conditional_edges(
    "approval",
    check_approval,
    {
        "save_order": "save_order",
        "reject_order": "reject_order"
    }
)

builder.add_edge("save_order", END)
builder.add_edge("reject_order", END)


# --------------------------------
# 10. COMPILE WITH CHECKPOINTER
# --------------------------------

checkpointer = InMemorySaver()

graph = builder.compile(
    checkpointer=checkpointer
)


# --------------------------------
# 11. TEST FUNCTION
# --------------------------------

def test_order(approved, thread_id):

    order = OrderHandoff(
        customer_name="Ravi",
        cake_name="Plum Cake",
        quantity=2,
        eggless=True,
        delivery_date="24-12-2026"
    )

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    # First run: graph pauses at interrupt
    result = graph.invoke(
        {
            "order": order.model_dump(),
            "approved": None,
            "status": "New"
        },
        config=config
    )

    print("\nApproval request:")
    print(result["__interrupt__"][0].value)

    # Resume with human decision
    print("\nHuman decision:", approved)

    result = graph.invoke(
        Command(resume=approved),
        config=config
    )

    print("\nFinal status:", result["status"])


# --------------------------------
# 12. RUN BOTH TEST CASES
# --------------------------------

if __name__ == "__main__":

    print("\n========== YES PATH ==========")

    test_order(
        approved=True,
        thread_id="order-yes"
    )

    print("\n========== NO PATH ==========")

    test_order(
        approved=False,
        thread_id="order-no"
    )
