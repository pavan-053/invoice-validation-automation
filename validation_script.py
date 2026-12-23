import csv
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

CENT = Decimal("0.01")

REQUIRED_FIELDS = [
    "invoice_id",
    "date",
    "customer_code",
    "quantity",
    "unit_price",
    "tax_rate"
]


def validate_and_calculate(row):

    for field in REQUIRED_FIELDS:
        if field not in row or not str(row[field]).strip():
            raise ValueError(f"{field} is missing or empty")

    try:
        quantity = Decimal(row["quantity"])
        unit_price = Decimal(row["unit_price"])
        tax_rate = Decimal(row["tax_rate"])

    except InvalidOperation:
        raise ValueError("Invalid numeric value")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero")

    if unit_price < 0:
        raise ValueError("Unit price cannot be negative")

    if tax_rate < 0:
        raise ValueError("Tax rate cannot be negative")

    subtotal = (quantity * unit_price).quantize(
        CENT, rounding=ROUND_HALF_UP
    )

    tax_amount = (
        subtotal * tax_rate / Decimal("100")
    ).quantize(CENT, rounding=ROUND_HALF_UP)

    invoice_total = (subtotal + tax_amount).quantize(
        CENT, rounding=ROUND_HALF_UP
    )

    result = dict(row)

    result["subtotal"] = f"{subtotal:.2f}"
    result["tax_amount"] = f"{tax_amount:.2f}"
    result["invoice_total"] = f"{invoice_total:.2f}"

    return result


def process_csv():

    valid_rows = []
    rejected_rows = []

    with open(
        "practice-data.csv",
        "r",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        reader = csv.DictReader(file)

        for line, row in enumerate(reader, start=2):

            try:
                valid_rows.append(validate_and_calculate(row))

            except ValueError as error:

                rejected_rows.append({
                    "source_line": line,
                    "invoice_id": row.get("invoice_id", ""),
                    "reason": str(error)
                })

    output_fields = REQUIRED_FIELDS + [
        "subtotal",
        "tax_amount",
        "invoice_total"
    ]

    with open(
        "output/invoice-totals.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(file, fieldnames=output_fields)
        writer.writeheader()
        writer.writerows(valid_rows)

    with open(
        "output/rejected-rows.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        fields = ["source_line", "invoice_id", "reason"]

        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rejected_rows)

    return len(valid_rows), len(rejected_rows)


def run_tests():

    tests = [
        {
            "test_id": "T01",
            "test_case": "Normal Input",
            "row": {
                "invoice_id": "SYN-001",
                "date": "2026-01-01",
                "customer_code": "SYN-01",
                "quantity": "2",
                "unit_price": "100",
                "tax_rate": "10"
            },
            "expected": "Accepted; total=220.00"
        },
        {
            "test_id": "T02",
            "test_case": "Missing Quantity",
            "row": {
                "invoice_id": "SYN-002",
                "date": "2026-01-02",
                "customer_code": "SYN-02",
                "quantity": "",
                "unit_price": "50",
                "tax_rate": "5"
            },
            "expected": "Rejected; quantity is missing or empty"
        },
        {
            "test_id": "T03",
            "test_case": "Zero Quantity",
            "row": {
                "invoice_id": "SYN-003",
                "date": "2026-01-03",
                "customer_code": "SYN-03",
                "quantity": "0",
                "unit_price": "75",
                "tax_rate": "5"
            },
            "expected": "Rejected; Quantity must be greater than zero"
        }
    ]

    results = []

    for test in tests:

        try:
            result = validate_and_calculate(test["row"])

            observed = f"Accepted; total={result['invoice_total']}"

        except ValueError as error:
            observed = f"Rejected; {error}"

        results.append({
            "test_id": test["test_id"],
            "test_case": test["test_case"],
            "expected": test["expected"],
            "observed": observed,
            "pass_fail": (
                "PASS" if observed == test["expected"] else "FAIL"
            ),
            "evidence": "Executed using validation_script.py"
        })

    with open(
        "evidence/validation-evidence.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        fields = [
            "test_id",
            "test_case",
            "expected",
            "observed",
            "pass_fail",
            "evidence"
        ]

        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(results)

    return results


def main():

    Path("output").mkdir(exist_ok=True)
    Path("evidence").mkdir(exist_ok=True)

    valid, rejected = process_csv()

    results = run_tests()

    passed = sum(
        test["pass_fail"] == "PASS"
        for test in results
    )

    summary = (
        "Invoice Validation Completed!\n"
        f"Valid invoices: {valid}\n"
        f"Rejected invoices: {rejected}\n"
        f"Validation tests passed: {passed}/3\n"
    )

    print(summary)

    with open("output/run-summary.txt", "w") as file:
        file.write(summary)


if __name__ == "__main__":
    main()