# BudgetMate - Shared JSON Contract

## Daily Budget
{"type":"daily_budget","amount":80000,"days":20}

Formula: amount / days
Expected: 4000

## Savings Goal
{"type":"savings_goal","target":300000,"monthly_savings":25000}

Formula: ceil(target / monthly_savings)
Expected: 12 months

## Expense Percentage
{"type":"expense_percentage","expense":60000,"income":200000}

Formula: expense / income * 100
Expected: 30

## Python Interfaces

nlp.py (Abenezer):
parse_question(question: str) -> dict

finance.py (Makishev):
calculate(data: dict) -> dict

bot.py:
reply(question: str) -> dict

## Final Response

Answer:
{"type":"answer","value":4000,"text":"4000 KZT per day"}

Clarification:
{"type":"clarify","value":null,"text":"How many days?"}

Refusal:
{"type":"refuse","value":null,"text":"Unsupported question."}

## Rules
- Never invent missing information.
- Reject division by zero.
- Reject invalid negative amounts.
- Support different question phrasings.
- Python performs calculations.
- Qwen extracts structured information.
- No external Python packages.
- No cloud AI or internet during execution.
- Final bot.py must be self-contained.

## Internal NLP Rules

Missing information:
{"type":"daily_budget","amount":80000,"days":null}

Unsupported question:
{"type":"other"}

- Missing numerical fields must be null.
- Unsupported questions must use type "other".
- calculate(data) handles validation and final responses.

## Internal NLP Rules

Missing information:
{"type":"daily_budget","amount":80000,"days":null}

Unsupported question:
{"type":"other"}

- Missing numerical fields must be null.
- Unsupported questions must use type "other".
- calculate(data) handles validation and final responses.
