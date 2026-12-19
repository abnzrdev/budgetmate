
import math


def is_valid_number(value):
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(value)
    )


def daily_budget(amount, days):
    if not is_valid_number(amount) or not is_valid_number(days):
        raise ValueError("Please provide valid numbers.")

    if amount < 0:
        raise ValueError("Amount cannot be negative.")

    if days <= 0:
        raise ValueError("Days must be greater than zero.")

    return amount / days


def savings_goal(target, monthly_savings):
    if not is_valid_number(target) or not is_valid_number(monthly_savings):
        raise ValueError("Please provide valid numbers.")

    if target < 0:
        raise ValueError("Target cannot be negative.")

    if monthly_savings <= 0:
        raise ValueError("Monthly savings must be greater than zero.")

    return math.ceil(target / monthly_savings)


def expense_percentage(expense, income):
    if not is_valid_number(expense) or not is_valid_number(income):
        raise ValueError("Please provide valid numbers.")

    if expense < 0:
        raise ValueError("Expense cannot be negative.")

    if income <= 0:
        raise ValueError("Income must be greater than zero.")

    return (expense / income) * 100


def clarify(text):
    return {
        "type": "clarify",
        "value": None,
        "text": text
    }


def calculate(data: dict) -> dict:
    if not isinstance(data, dict):
        return clarify("Please rephrase your question.")

    question_type = data.get("type")

    try:
        if question_type == "daily_budget":
            amount = data.get("amount")
            days = data.get("days")

            if amount is None:
                return clarify("How much money do you have?")

            if days is None:
                return clarify("How many days?")

            value = daily_budget(amount, days)
            text = f"{value:.2f} KZT per day"

        elif question_type == "savings_goal":
            target = data.get("target")
            monthly_savings = data.get("monthly_savings")

            if target is None:
                return clarify("What is your savings target?")

            if monthly_savings is None:
                return clarify("How much do you save monthly?")

            value = savings_goal(target, monthly_savings)
            text = f"You need {value} month(s)."

        elif question_type == "expense_percentage":
            expense = data.get("expense")
            income = data.get("income")

            if expense is None:
                return clarify("What is your expense amount?")

            if income is None:
                return clarify("What is your income?")

            value = expense_percentage(expense, income)
            text = f"Your expense is {value:.2f}% of your income."

        else:
            return {
                "type": "refuse",
                "value": None,
                "text": "Unsupported question."
            }

        if not math.isfinite(value):
            return clarify("The calculated result is too large.")

        return {
            "type": "answer",
            "value": value,
            "text": text
        }

    except (ValueError, TypeError, ZeroDivisionError, OverflowError) as error:
        return clarify(str(error))


if __name__ == "__main__":
    print(daily_budget(80000, 20))
    print(savings_goal(300000, 25000))
    print(expense_percentage(60000, 200000))

    print(calculate({
        "type": "daily_budget",
        "amount": 80000,
        "days": 20
    }))

    print(calculate({
        "type": "daily_budget",
        "amount": 80000,
        "days": None
    }))

    print(calculate({
        "type": "other"
    }))
