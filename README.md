# WayFonix – Gate 1: Python Fundamentals

## Project Overview

This repository contains the solutions for two Python programming tasks completed as part of the **WayFonix Training & Employment Program – Python Development, Gate 1**.

The project focuses on Python fundamentals, file handling, JSON processing, data validation, duplicate detection, conditional logic, functions, and error handling.

### Tasks Completed

1. **Duplicate Record Detector** – Identifies duplicate customer records based on customer ID, email address, and phone number.
2. **Smart Discount Engine** – Calculates discounts on purchases based on quantity, customer category, and purchase value.

---

## Project Structure

```text
python-fundamentals-gate1/
│
├── sample_data/
│   ├── customers.json
│   └── purchases.json
│
├── outputs/
│   └── sample_outputs.txt
│
├── duplicate_record_detector.py
├── smart_discount_engine.py
├── README.md
└── requirements.txt
```

---

# Task 1: Duplicate Record Detector

## 1. Objective

The Duplicate Record Detector processes customer records stored in a JSON file and identifies duplicate entries using three fields:

- Customer ID
- Email address
- Phone number

It also validates customer records and identifies invalid entries before performing duplicate detection.

## 2. Features

- Reads customer data from a JSON file.
- Validates the structure and required fields of each customer record.
- Normalizes email addresses by removing extra spaces and converting them to lowercase.
- Normalizes phone numbers by removing spaces and hyphens.
- Detects duplicate customer IDs, email addresses, and phone numbers.
- Reports invalid records with their corresponding reasons.
- Handles missing files and invalid JSON data.

## 3. Validation Rules

| Field | Validation |
|---|---|
| ID | Must be a string or integer |
| Name | Must be a non-empty string |
| Email | Must be a valid basic email format |
| Phone | Must contain exactly 10 digits after normalization |

Records that fail validation are excluded from duplicate detection.

## 4. Approach and Algorithm

The solution uses Python dictionaries to maintain previously encountered customer records.

Three separate dictionaries are maintained:

- `seen_ids` – Stores previously encountered customer IDs.
- `seen_emails` – Stores normalized email addresses.
- `seen_phones` – Stores normalized phone numbers.

For each customer record:

1. Validate the customer record.
2. If invalid, store it in the invalid records list.
3. Normalize the email and phone number.
4. Check whether the ID, email, or phone already exists.
5. If a duplicate is found, record the relevant customer positions.
6. Otherwise, store the current record in the corresponding dictionary.
7. Display the duplicate report and invalid records.

## 5. Important Functions

| Function | Purpose |
|---|---|
| `normalize_email()` | Normalizes email addresses |
| `normalize_phone()` | Removes spaces and hyphens from phone numbers |
| `validate_customer()` | Validates customer records |
| `load_customers()` | Reads and loads customer data from JSON |
| `detect_duplicates()` | Detects duplicate IDs, emails, and phone numbers |
| `display_report()` | Displays duplicate and invalid record reports |

## 6. Test Scenarios

The implementation can be tested with the following scenarios:

- Duplicate customer IDs.
- Duplicate email addresses.
- Duplicate phone numbers.
- Email addresses with different capitalization.
- Phone numbers with different spacing or hyphen formatting.
- Missing required fields.
- Invalid email formats.
- Invalid phone numbers.
- Empty customer lists.

## 7. Complexity Analysis

Let `n` represent the total number of customer records.

- **Time Complexity:** O(n) average case, because dictionary lookups and insertions take O(1) average time.
- **Space Complexity:** O(n), because dictionaries and result collections may store information about the customer records.

---

# Task 2: Smart Discount Engine

## 1. Objective

The Smart Discount Engine calculates the final payable amount for customer purchases by applying discounts based on:

- Purchase quantity.
- Customer category.
- Total purchase value.

The program reads purchase records from a JSON file, validates each record, calculates applicable discounts, and generates a purchase summary.

## 2. Discount Rules

### A. Quantity-Based Discount

| Purchase Quantity | Discount |
|---|---:|
| 1–4 items | 0% |
| 5–9 items | 5% |
| 10 or more items | 10% |

### B. Customer Category Discount

| Customer Category | Discount |
|---|---:|
| New | 0% |
| Regular | 5% |
| Premium | 10% |

### C. Purchase Value Discount

| Purchase Subtotal | Discount |
|---|---:|
| Below ₹5,000 | 0% |
| ₹5,000–₹9,999.99 | 3% |
| ₹10,000 or above | 5% |

**Note:** All applicable discounts are added together, and the combined discount is capped at a maximum of 30%.

## 3. Calculation Formula

First, calculate the purchase subtotal:

`Subtotal = Unit Price × Quantity`

Then calculate the combined discount:

`Total Discount = Quantity Discount + Category Discount + Value Discount`

The combined discount is limited to 30%.

Calculate the discount amount:

`Discount Amount = Subtotal × Total Discount Percentage / 100`

Finally, calculate the payable amount:

`Final Amount = Subtotal − Discount Amount`

All monetary results are rounded to two decimal places.

## 4. Features

- Reads purchase records from a JSON file.
- Validates purchase details before calculations.
- Applies quantity-based discounts.
- Applies customer category discounts.
- Applies purchase-value discounts.
- Combines discounts with a maximum limit of 30%.
- Calculates total savings and final payable amounts.
- Handles invalid purchase records.
- Executes multiple test scenarios.
- Displays individual purchase reports and summary totals.

## 5. Validation Rules

| Field | Validation |
|---|---|
| Order ID | Must be a string or integer |
| Customer Name | Must be a non-empty string |
| Customer Category | Must be New, Regular, or Premium |
| Product | Must be a non-empty string |
| Unit Price | Must be a positive finite number |
| Quantity | Must be a positive integer |

Invalid purchase records are excluded from discount calculations and reported with the reason for rejection.

## 6. Approach and Algorithm

For each purchase record:

1. Validate the purchase information.
2. Reject invalid records and display the reason.
3. Calculate the subtotal using unit price and quantity.
4. Determine the quantity-based discount.
5. Determine the customer category discount.
6. Determine the purchase-value discount.
7. Add all applicable discounts.
8. Apply the maximum discount limit of 30%.
9. Calculate the discount amount and final payable amount.
10. Update the summary totals.

The program also executes the test scenarios stored in the `test_cases` section of the JSON input file.

## 7. Important Functions

| Function | Purpose |
|---|---|
| `validate_purchase()` | Validates purchase records |
| `get_quantity_discount()` | Calculates quantity-based discounts |
| `get_category_discount()` | Calculates category-based discounts |
| `get_value_discount()` | Calculates purchase-value discounts |
| `calculate_discount()` | Calculates total discount and final payable amount |
| `display_report()` | Displays purchase details and summary |
| `load_purchases()` | Loads purchase data and test cases from JSON |
| `run_test_cases()` | Executes the defined test scenarios |
| `main()` | Controls the program execution |

## 8. Test Scenarios

The Smart Discount Engine supports testing of the following scenarios:

- Quantity boundary: 4 items.
- Quantity boundary: 5 items.
- Quantity boundary: 10 items.
- New, Regular, and Premium customer categories.
- Purchase subtotal just below ₹5,000.
- Purchase subtotal exactly ₹5,000.
- Purchase subtotal exactly ₹10,000.
- Zero quantity.
- Negative unit price.
- Invalid customer category.
- Missing product field.
- Multiple invalid purchase records.
- Empty purchase list.

These scenarios help verify discount boundaries and input validation behavior.

## 9. Complexity Analysis

Let `n` represent the number of purchase records.

- **Time Complexity:** O(n), because each purchase is validated and processed once, with a constant number of discount calculations.
- **Space Complexity:** O(n) in the overall implementation when storing input records and test scenarios. The calculation for an individual purchase uses O(1) additional space.

---

# Error Handling

Both programs include error handling for common file and data issues.

- `FileNotFoundError` – Handles missing input files.
- `json.JSONDecodeError` – Handles incorrectly formatted JSON files.
- `OSError` – Handles file-related operating system errors.
- `ValueError` – Handles invalid JSON structures and data format requirements.

Invalid individual records are reported without stopping the processing of other records.

---

# How to Run the Project

## Prerequisites

- Python 3.x
- Visual Studio Code or another Python-compatible editor

No external Python packages are required. The project uses Python standard library modules.

## Step 1: Clone the Repository

```bash
git clone https://github.com/TanyaGupta1010/wayfonix-python-fundamentals-gate1
```

## Step 2: Open the Project Directory

```bash
cd python-fundamentals-gate1
```

## Step 3: Run Task 1

```bash
python duplicate_record_detector.py
```

## Step 4: Run Task 2

```bash
python smart_discount_engine.py
```

## Step 5: View the Output

The programs display their reports in the terminal. Sample execution outputs can also be stored in the `outputs/` directory.

---

# Learning Outcomes

Through these tasks, the following Python concepts were practiced:

- Python functions and modular programming.
- Conditional statements and loops.
- Lists and dictionaries.
- JSON file handling.
- File operations using `pathlib`.
- Input validation and data normalization.
- Exception handling.
- Dictionary-based duplicate detection.
- Mathematical calculations and rounding.
- Test scenario design and execution.
- Time and space complexity analysis.

---

# Conclusion

Both tasks demonstrate the practical application of Python fundamentals to real-world data-processing problems.

The Duplicate Record Detector focuses on data validation, normalization, and duplicate identification, while the Smart Discount Engine focuses on business rules, conditional calculations, and purchase processing.

The solutions are organized into separate Python files and use JSON files for input, making them easy to execute, test, and maintain.

**Program Status:** Both tasks implemented with sample data and test scenarios.