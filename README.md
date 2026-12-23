# Invoice Validation Automation

## 1. Project Description

Invoice Validation Automation is a Python-based project developed to validate invoice data and calculate invoice totals automatically.

The main objective is to validate positive quantities and calculate invoice totals using Decimal arithmetic.

This project uses fictional practice data.

## 2. Technologies Used

- Python 3
- CSV Module
- Decimal Module
- VS Code

## 3. Project Structure

```text
invoice_validation_submission/
│
├── practice-data.csv
├── data-dictionary.csv
├── validation-template-original.csv
├── validation_script.py
├── README.md
│
├── output/
│   ├── invoice-totals.csv
│   ├── rejected-rows.csv
│   └── run-summary.txt
│
└── evidence/
    └── validation-evidence.csv
```

## 4. Input Files

### practice-data.csv
Contains fictional invoice records used for validation.

### data-dictionary.csv
Contains descriptions of invoice fields.

### validation-template-original.csv
Contains the original validation test template.

## 5. Validation Rules

The system checks the following conditions:

1. Required fields must not be empty.
2. Quantity must be greater than zero.
3. Unit price cannot be negative.
4. Tax rate cannot be negative.
5. Numeric values must be valid.

## 6. Invoice Calculation

The system calculates invoice amounts using Python Decimal arithmetic.

**Subtotal:**

Quantity × Unit Price

**Tax Amount:**

Subtotal × Tax Rate / 100

**Invoice Total:**

Subtotal + Tax Amount

All monetary values are rounded to two decimal places using ROUND_HALF_UP.

## 7. Execution Steps

### Step 1: Install Python

Install Python 3.9 or later.

### Step 2: Open Project

Open the project folder in Visual Studio Code.

### Step 3: Open Terminal

Run the following command:

```powershell
python validation_script.py
```

## 8. Output Files

The program generates the following files:

- `invoice-totals.csv` – Contains validated invoices and calculated totals.
- `rejected-rows.csv` – Contains invalid records and rejection reasons.
- `run-summary.txt` – Contains execution summary.
- `validation-evidence.csv` – Contains validation test results.

## 9. Validation Test Cases

### T01 – Normal Input

Expected Result: Invoice should be accepted and total calculated correctly.

### T02 – Missing Input

Expected Result: Invoice should be rejected when quantity is empty.

### T03 – Constraint Violation

Expected Result: Invoice should be rejected when quantity is zero.

## 10. Assumptions

- Tax rate is considered a percentage.
- Quantity must be positive.
- Unit price and tax rate must be non-negative.
- Monetary values are calculated using Decimal arithmetic.
- Two decimal places are used for monetary results.

## 11. Limitations

- The project uses fictional practice data.
- Currency conversion is not included.
- Discount and shipping calculations are not included.
- Date and customer-code formats are not validated.
- No real client or production data is used.

## 12. Conclusion

The Invoice Validation Automation project successfully demonstrates automated invoice validation and invoice total calculation using Python Decimal arithmetic.

It also generates validation evidence for normal input, missing input, and constraint violation test cases.