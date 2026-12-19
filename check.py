
import csv
import math
from bot import reply


def check_answer(result, expected_type, expected_value):
    # Check response format
    if not isinstance(result, dict):
        return False

    if set(result.keys()) != {"type", "value", "text"}:
        return False

    if not isinstance(result["text"], str):
        return False

    # Check response type
    if result["type"] != expected_type:
        return False

    # Clarify and refuse must have None as value
    if expected_type in ("clarify", "refuse"):
        return result["value"] is None

    # Check numerical answer
    actual_value = result["value"]

    if not isinstance(actual_value, (int, float)):
        return False

    if isinstance(actual_value, bool):
        return False

    if not math.isfinite(actual_value):
        return False

    expected_value = float(expected_value)

    # Allow 1% numerical error
    return math.isclose(
        actual_value,
        expected_value,
        rel_tol=0.01,
        abs_tol=0.0
    )


def main():
    total = 0
    passed = 0
    failed = 0

    with open("questions.csv", "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            total += 1

            message = row["message"]
            expected_type = row["type"]
            expected_value = row["value"]

            print(f"\nTest {total}: {message}")

            try:
                result = reply(message)

                if check_answer(
                    result,
                    expected_type,
                    expected_value
                ):
                    passed += 1
                    print("PASS")
                else:
                    failed += 1
                    print("FAIL")
                    print(f"Expected type: {expected_type}")
                    print(f"Expected value: {expected_value}")
                    print(f"Actual response: {result}")

            except Exception as error:
                failed += 1
                print(f"ERROR: {error}")

    accuracy = (passed / total * 100) if total else 0

    print("\n" + "=" * 40)
    print("BUDGETMATE TEST RESULTS")
    print("=" * 40)
    print(f"Total questions: {total}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Accuracy: {accuracy:.2f}%")
    print("=" * 40)


if __name__ == "__main__":
    main()
