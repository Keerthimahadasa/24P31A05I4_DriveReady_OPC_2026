
import logging
import uuid

from langgraph.types import Command
from langgraph.errors import GraphRecursionError

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(message)s",
    handlers=[
        logging.FileHandler("team.log"),
        logging.StreamHandler()
    ]
)

from team import graph

print("Welcome to Sweet Crumbs Home Bakery!")
print("Type a customer message, or start with 'Owner:' for owner requests.")
print("Type 'quit' to stop.")

while True:
    msg = input("\n> ").strip()

    if msg.lower() == "quit":
        print("Thank you for visiting Sweet Crumbs!")
        break

    if not msg:
        continue

    config = {
        "configurable": {"thread_id": str(uuid.uuid4())},
        "recursion_limit": 15
    }

    try:
        result = graph.invoke(
            {"message": msg, "done": []},
            config
        )

        # Check whether owner approval is required
        if "__interrupt__" in result:
            o = result["__interrupt__"][0].value["order"]

            print(
                f"\nOWNER, approve?\n"
                f"Customer: {o['name']}\n"
                f"Item: {o['qty']} x {o['item']}\n"
                f"Date: {o['date']}\n"
                f"Total: Rs {o['total']}"
            )

            approval = input("Enter yes / no: ").strip().lower()

            result = graph.invoke(
                Command(resume=approval),
                config
            )

        # Display the final result
        print("DEBUG RESULT:", result)
        print("Bot:", result.get(
            "reply",
            "Sorry, I couldn't generate a response."
        ))

    except GraphRecursionError:
        print(
            "Bot: Sorry, that took longer than expected. "
            "The owner will reply personally."
        )

    except Exception:
        logging.getLogger("team").exception("error")
        print("Bot: Sorry, something went wrong. Please try again.")
