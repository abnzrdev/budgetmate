# BudgetMate — NLP Final Project

**Kazakh-British Technical University**

## Team Members

- Abenezer Alemayehu Lemma — 24B032232
- Yersultan Makishev — 24B031870

## 1. Project Topic

BudgetMate is a personal finance assistant that understands
natural-language questions about daily spending, savings goals,
and expense percentages. It operates locally without requiring
internet access during inference.

## 2. How the Bot Works

We use Qwen 3.5 9B (q4_K_M) through Ollama to classify the
user's intent and extract numerical information into JSON.
Missing information is represented as null.

The extracted data is passed to Python functions that calculate
the answer using deterministic financial formulas:

- Daily budget = available money / number of days.
- Savings duration = ceil(target / monthly savings).
- Expense percentage = (expense / income) * 100.

The reply() function coordinates the NLP and finance engines
and returns one of three response types: answer, clarify,
or refuse.

The AI model only understands the question. Python performs
the calculations. The project uses standard Python libraries.

## 3. Evaluation Results

We tested the complete system using check.py with 20 questions
and a numerical tolerance of 1%.

| Category | Correct | Accuracy |
|----------|---------|----------|
| Answer | 14/14 | 100% |
| Clarify | 3/3 | 100% |
| Refuse | 3/3 | 100% |
| Overall | 20/20 | 100% |

- Average CPU response time: 25.83 seconds.
- Fastest response: 20.76 seconds.
- Slowest response: 29.72 seconds.
- Additional edge-case tests: 10/10 passed.
- Standalone submission regression tests: 7/7 passed. All three documented failures were verified as corrected.
- [Screenshot evidence: historical error replay](https://github.com/abnzrdev/budgetmate/blob/main/docs/evidence/historical-error-replay.webp) · [Standalone test results](https://github.com/abnzrdev/budgetmate/blob/main/docs/evidence/standalone-tests.webp).

## 4. Error Analysis and Fixes

### Error 1 — Indirect budgeting request

Question: "Make 45k last two weeks."

Wrong result: The NLP engine classified the question as other.

Reason: The indirect expression of a daily budget was not
recognized correctly.

Fix: We clarified the daily_budget intent description and
provided examples of time conversion and indirect requests.

Corrected result: 45000 KZT over 14 days was extracted.

### Error 2 — Missing expense information

Question: "My salary is 250k. What percentage goes to rent?"

Wrong result: The NLP engine classified the question as other.

Reason: Missing expense information likely caused the model
to reject a supported financial question.

Fix: We explicitly instructed the model to preserve the intent
when information is missing and return null for absent values.

Corrected result: "What is your expense amount?"

### Error 3 — Implicit savings goal

Question: "I want to buy a laptop for 450000 KZT and
save 50000 each month."

Wrong result: "Unsupported question."

Reason: The savings goal was expressed as a statement rather
than an explicit question.

Fix: We added a general instruction explaining that supported
financial intents can be expressed as statements, including
purchase targets and regular monthly savings.

Corrected result: "You need 9 month(s)."

We also verified the fix using different purchase targets,
including a phone and a bicycle.

## 5. Conclusion

Our initial NLP benchmark achieved 65% accuracy. After
improving the system prompt, it achieved 100%.

The integrated system initially achieved 95% accuracy.
After improving implicit intent recognition, all 20 questions
passed successfully.

BudgetMate demonstrates how a local language model can be
combined with deterministic Python code to provide accurate
and explainable calculations. CPU inference speed remains
a limitation, and accuracy on unseen questions may vary.
