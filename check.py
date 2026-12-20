import csv
import math
import sys
from pathlib import Path
from time import perf_counter
from bot import reply

# Terminal colours
COLOR = sys.stdout.isatty()
GREEN = "\033[92m" if COLOR else ""
RED = "\033[91m" if COLOR else ""
CYAN = "\033[96m" if COLOR else ""
YELLOW = "\033[93m" if COLOR else ""
BOLD = "\033[1m" if COLOR else ""
RESET = "\033[0m" if COLOR else ""


def check_answer(result, expected_type, expected_value):
    if not isinstance(result, dict):
        return False

    if set(result.keys()) != {"type", "value", "text"}:
        return False

    if not isinstance(result["text"], str):
        return False

    if result["type"] != expected_type:
        return False

    if expected_type in ("clarify", "refuse"):
        return result["value"] is None

    actual = result["value"]

    if type(actual) not in (int, float):
        return False

    if not math.isfinite(actual):
        return False

    expected = float(expected_value)

    return abs(actual - expected) <= 0.01 * abs(expected)


def main():
    path = Path(__file__).with_name("questions.csv")

    with path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames != ["message", "type", "value"]:
            raise ValueError("Invalid CSV header")

        questions = list(reader)

    passed = 0
    failures = []
    times = []

    stats = {
        "answer": [0, 0],
        "clarify": [0, 0],
        "refuse": [0, 0]
    }

    print(f"\n{CYAN}{BOLD}{'=' * 65}")
    print("           💰 BUDGETMATE — SYSTEM BENCHMARK")
    print(f"{'=' * 65}{RESET}")
    print(f"Model: Qwen 3.5 9B")
    print(f"Questions: {len(questions)}")
    print("Numerical tolerance: 1%")
    print("Testing NLP + Finance integration\n")

    for i, row in enumerate(questions, 1):
        message = row["message"]
        expected_type = row["type"]
        expected_value = row["value"]

        stats[expected_type][1] += 1

        print(f"{CYAN}{'─' * 65}{RESET}")
        print(f"{BOLD}📝 TEST {i:02}/{len(questions)}{RESET}")
        print(f"👤 Question: {message}", flush=True)

        start = perf_counter()

        try:
            result = reply(message)

            correct = check_answer(
                result, expected_type, expected_value
            )

        except Exception as error:
            result = {"error": str(error)}
            correct = False

        elapsed = perf_counter() - start
        times.append(elapsed)

        print(f"🎯 Expected type: {expected_type}")
        print(f"🎯 Expected value: {expected_value or 'None'}")
        print(f"🤖 BudgetMate: {result.get('text', result)}")
        print(f"📊 Actual type: {result.get('type', 'error')}")
        print(f"📊 Actual value: {result.get('value')}")
        print(f"⏱  Response time: {elapsed:.2f}s")

        if correct:
            passed += 1
            stats[expected_type][0] += 1
            print(f"{GREEN}✅ PASS{RESET}\n")
        else:
            failures.append((message, row, result))
            print(f"{RED}❌ FAIL{RESET}\n")

    total = len(questions)
    failed = total - passed
    accuracy = passed / total * 100 if total else 0

    print(f"\n{CYAN}{BOLD}{'=' * 65}")
    print("                 📊 FINAL RESULTS")
    print(f"{'=' * 65}{RESET}")

    print(f"📝 Total questions:    {total}")
    print(f"{GREEN}✅ Passed:             {passed}{RESET}")
    print(f"{RED}❌ Failed:             {failed}{RESET}")
    print(f"🎯 Accuracy:           {accuracy:.2f}%")

    if times:
        print(f"⏱  Average time:       {sum(times)/total:.2f}s")
        print(f"⚡ Fastest response:   {min(times):.2f}s")
        print(f"🐢 Slowest response:   {max(times):.2f}s")
        print(f"⌛ Total time:         {sum(times):.2f}s")

    filled = round(accuracy / 5)
    bar = "█" * filled + "░" * (20 - filled)

    print(f"\n{GREEN}[{bar}] {accuracy:.2f}%{RESET}")

    print(f"\n{BOLD}📋 PERFORMANCE BY CATEGORY{RESET}")

    for category, (correct, count) in stats.items():
        score = correct / count * 100 if count else 0
        print(f"{category:<12} {correct}/{count} ({score:.1f}%)")

    if failures:
        print(f"\n{RED}{BOLD}🔍 FAILED QUESTIONS{RESET}")

        for message, expected, actual in failures:
            print(f"\nQuestion: {message}")
            print(f"Expected: {expected}")
            print(f"Actual:   {actual}")

    elif total:
        print(f"\n{GREEN}🏆 ALL TESTS PASSED!{RESET}")

    print("=" * 65)

    return 0 if total and failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
