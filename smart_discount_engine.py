
import json
import math
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

# Validate purchase records
def validate_purchase(purchase):

    if not isinstance(purchase, dict):
        return False, "Record must be a JSON object"

    required_fields = [
        "order_id",
        "customer_name",
        "customer_category",
        "product",
        "unit_price",
        "quantity"
    ]

    for field in required_fields:
        if field not in purchase or purchase[field] is None:
            return False, f"Missing field: {field}"

        if isinstance(purchase[field], str) and not purchase[field].strip():
            return False, f"Empty field: {field}"

    # Validate text fields
    text_fields = ["customer_category", "customer_name", "product"]

    for field in text_fields:
        if not isinstance(purchase[field], str):
            return False, f"Invalid {field}"

    # Validate order ID
    if isinstance(purchase["order_id"], bool) or not isinstance(
        purchase["order_id"], (int, str)
    ):
        return False, "Invalid order ID"

    # Validate unit price
    price = purchase["unit_price"]

    if isinstance(price, bool) or not isinstance(price, (int, float)):
        return False, "Unit price must be numeric"

    if not math.isfinite(price) or price <= 0:
        return False, "Unit price must be a positive finite number"

    # Validate quantity
    quantity = purchase["quantity"]

    if isinstance(quantity, bool) or not isinstance(quantity, int):
        return False, "Quantity must be a positive integer"

    if quantity <= 0:
        return False, "Quantity must be greater than zero"

    # Validate customer category
    category = purchase["customer_category"].strip().lower()

    valid_categories = ["new", "regular", "premium"]

    if category not in valid_categories:
        return False, "Invalid customer category"

    return True, "Valid purchase"


# Calculate quantity-based discount
def get_quantity_discount(quantity):

    if quantity >= 10:
        return 10
    elif quantity >= 5:
        return 5

    return 0


# Calculate customer category discount
def get_category_discount(category):

    discounts = {
        "new": 0,
        "regular": 5,
        "premium": 10
    }

    return discounts[category.strip().lower()]


# Calculate purchase-value discount
def get_value_discount(subtotal):

    if subtotal >= 10000:
        return 5
    elif subtotal >= 5000:
        return 3

    return 0


# Calculate final discount and payable amount
def calculate_discount(purchase):

    unit_price = purchase["unit_price"]
    quantity = purchase["quantity"]
    category = purchase["customer_category"]

    subtotal = unit_price * quantity

    quantity_discount = get_quantity_discount(quantity)
    category_discount = get_category_discount(category)
    value_discount = get_value_discount(subtotal)

    # Combine discounts, with a maximum limit of 30%
    total_discount_percentage = min(
        quantity_discount + category_discount + value_discount,
        30
    )

    discount_amount = round(
        subtotal * total_discount_percentage / 100, 2
    )

    final_amount = round(subtotal - discount_amount, 2)

    return {
        "subtotal": round(subtotal, 2),
        "quantity_discount": quantity_discount,
        "category_discount": category_discount,
        "value_discount": value_discount,
        "total_discount_percentage": total_discount_percentage,
        "discount_amount": discount_amount,
        "final_amount": final_amount
    }


# Display purchase report
def display_report(purchases):

    valid_count = 0
    invalid_count = 0
    total_savings = 0
    total_payable = 0

    for index, purchase in enumerate(purchases, start=1):

        is_valid, message = validate_purchase(purchase)

        if not is_valid:
            invalid_count += 1
            print(f"\nRecord {index}: INVALID")
            print("Reason:", message)
            continue

        result = calculate_discount(purchase)

        valid_count += 1
        total_savings += result["discount_amount"]
        total_payable += result["final_amount"]

        print("\n----------------------------------------")
        print("Order ID:", purchase["order_id"])
        print("Customer:", purchase["customer_name"])
        print("Category:", purchase["customer_category"])
        print("Product:", purchase["product"])
        print("Quantity:", purchase["quantity"])

        print(f"Subtotal: ₹{result['subtotal']:.2f}")

        print(
            f"Quantity Discount: "
            f"{result['quantity_discount']}%"
        )

        print(
            f"Category Discount: "
            f"{result['category_discount']}%"
        )

        print(
            f"Purchase Value Discount: "
            f"{result['value_discount']}%"
        )

        print(
            f"Total Discount: "
            f"{result['total_discount_percentage']}%"
        )

        print(
            f"Money Saved: "
            f"₹{result['discount_amount']:.2f}"
        )

        print(
            f"Final Payable Amount: "
            f"₹{result['final_amount']:.2f}"
        )

    print("\n========== SUMMARY ==========")
    print("Valid Purchases:", valid_count)
    print("Invalid Purchases:", invalid_count)
    print(f"Total Savings: ₹{total_savings:.2f}")
    print(f"Total Payable Amount: ₹{total_payable:.2f}")


# Load purchase data and test cases from JSON
def load_purchases(file_path):

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            raise ValueError("JSON root must be an object")

        if "purchases" not in data:
            raise ValueError("Missing purchases section")

        if "test_cases" not in data:
            raise ValueError("Missing test_cases section")

        if not isinstance(data["purchases"], list):
            raise ValueError("Purchases must be a list")

        if not isinstance(data["test_cases"], list):
            raise ValueError("Test cases must be a list")

        return data

    except FileNotFoundError:
        print("Error: Purchase file not found.")

    except json.JSONDecodeError:
        print("Error: Invalid JSON format.")

    except (OSError, ValueError) as error:
        print(f"Error: {error}")

    return None


# Execute all test scenarios
def run_test_cases(test_cases):

    print("\n========== TEST CASE EXECUTION ==========")

    for test in test_cases:

        if not isinstance(test, dict):
            print("\nInvalid test case: Expected a JSON object")
            continue

        case_name = test.get("case", "Unnamed test case")
        description = test.get("description", "No description")
        purchases = test.get("purchases")

        print("\n========================================")
        print("Test Case:", case_name)
        print("Description:", description)

        if not isinstance(purchases, list):
            print("Invalid test case: Purchases must be a list")
            continue

        display_report(purchases)

    print("\n========== TESTING COMPLETED ==========")


# Main function
def main():

    base_directory = Path(__file__).resolve().parent

    file_path = base_directory / "sample_data" / "purchases.json"

    data = load_purchases(file_path)

    if data is None:
        return

    # Process normal purchase records
    print("\n========== NORMAL PURCHASE ANALYSIS ==========")

    display_report(data["purchases"])

    # Execute edge-case test scenarios
    run_test_cases(data["test_cases"])


if __name__ == "__main__":
    main()
