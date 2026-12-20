# BudgetMate — NLP Final Project

**Kazakh-British Technical University**  
**Abenezer Alemayehu Lemma (24B032232)** · **Yersultan Makishev (24B031870)**

## 1. Topic and approach

BudgetMate is a local personal finance chatbot. We chose three tasks with clear, verifiable formulas:

| Supported intent | Required information | Python calculation |
| --- | --- | --- |
| Daily budget | Available money, days | Amount ÷ days |
| Savings goal | Target, monthly savings | Round target ÷ monthly savings up to a whole month |
| Expense percentage | Expense, income | Expense ÷ income × 100 |

The AI understands the language; Python calculates the answer. We use the prescribed local model `qwen3.5:9b-q4_K_M` via Ollama's local API and only standard Python libraries. No model training, cloud AI or internet access is required during inference.

## 2. How it works

```text
User message → Qwen (intent + JSON fields) → Python validation
             → financial calculation / clarification / refusal
             → reply(): type, value, text
```

For example, “Make 45k last two weeks” becomes `{"type":"daily_budget","amount":45000,"days":14}`, then Python returns **3,214.29 KZT per day**. Missing fields stay null; invalid values (such as zero days) are rejected. Unsupported messages receive a refusal. Each message is processed independently. The submitted `bot.py` includes both engines and exposes `reply(message)`.

## 3. Test results

We ran `check.py` on 20 questions, using a 1% numerical tolerance and checking the response type and value. The submitted CSV also includes one spelling-mistake case from our earlier 10-question edge-case run; it is not counted in the 20-question final benchmark.

| Expected response | Correct | Accuracy |
| --- | ---: | ---: |
| Answer | 14/14 | 100% |
| Clarify | 3/3 | 100% |
| Refuse | 3/3 | 100% |
| **Overall** | **20/20** | **100%** |

**CPU latency:** 25.83 s average (20.76–29.72 s). Additional edge-case tests: 10/10; final standalone regression tests: 7/7.

## 4. Three errors and how we fixed them

| Real test question | Initial failure and likely reason | Fix and verified result |
| --- | --- | --- |
| Make 45k last two weeks. | NLP returned `other`: indirect budgeting wording was not recognized. | Clarified the daily-budget intent and demonstrated week-to-day conversion. Correct: 3,214.29 KZT/day. |
| My salary is 250k. What percentage goes to rent? | NLP returned `other`: the missing expense likely caused misclassification. | Preserved the intent when a number is missing; set absent fields to null. Correct: “What is your expense amount?” |
| I want to buy a laptop for 450000 KZT and save 50000 each month. | Bot refused: the savings goal was implied, rather than asked explicitly. | Added a general rule for implicit financial intents and purchase targets. Correct: 9 months. Verified with other purchase targets. |

## 5. Conclusion and evidence

NLP development accuracy improved from 65% to 100%; the integrated benchmark improved from 95% to 100%. We reproduced the laptop failure using the earlier Git version and confirmed all three fixes in the standalone bot. CPU speed remains a limitation, and results on unseen questions may differ.

**Project repository:** https://github.com/abnzrdev/budgetmate

## Appendix — Screenshot Evidence

### Historical error replay

![Before and after correcting the laptop savings question][historical-image]

### Standalone regression tests — 7/7 passed

![Seven successful standalone functional tests][standalone-image]

[historical-image]: https://raw.githubusercontent.com/abnzrdev/budgetmate/c4f40b427f456a222f33347702a8df729db052f6/docs/evidence/historical-error-replay.webp
[standalone-image]: https://raw.githubusercontent.com/abnzrdev/budgetmate/c4f40b427f456a222f33347702a8df729db052f6/docs/evidence/standalone-tests.webp

