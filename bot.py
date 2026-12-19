from nlp import parse_question, NLPError
from finance import calculate


def reply(message: str) -> dict:
    data = parse_question(message)
    return calculate(data)


def main():
    print("BudgetMate - Personal Finance Assistant")
    print("Type 'exit' to quit.\n")

    while True:
        try:
            message = input("You: ").strip()

            if message.lower() in ("exit", "quit"):
                break

            if not message:
                continue

            result = reply(message)
            print(f"BudgetMate: {result['text']}\n")

        except NLPError as error:
            print(f"BudgetMate: {error}\n")

        except (KeyboardInterrupt, EOFError):
            break


if __name__ == "__main__":
    main()
