
import json
from pathlib import Path


# Normalize email
def normalize_email(email):
    return email.strip().lower()


# Normalize phone number
def normalize_phone(phone):
    return phone.replace(" ", "").replace("-", "").strip()


# Validate customer records
def validate_customer(customer):

    if not isinstance(customer, dict):
        return False, "Record must be a JSON object"

    required_fields = ["id", "name", "email", "phone"]

    for field in required_fields:

        if field not in customer or customer[field] is None:
            return False, f"Missing field: {field}"

        if isinstance(customer[field], str) and not customer[field].strip():
            return False, f"Empty field: {field}"

    if isinstance(customer["id"], bool) or not isinstance(
        customer["id"], (str, int)
    ):
        return False, "Invalid customer ID"

    if not isinstance(customer["name"], str):
        return False, "Invalid customer name"

    if not isinstance(customer["email"], str):
        return False, "Invalid email format"

    if not isinstance(customer["phone"], str):
        return False, "Invalid phone format"

    email = normalize_email(customer["email"])
    phone = normalize_phone(customer["phone"])

    if email.count("@") != 1:
        return False, "Invalid email address"

    local, domain = email.split("@")

    if not local or "." not in domain:
        return False, "Invalid email address"

    if domain.startswith(".") or domain.endswith("."):
        return False, "Invalid email address"

    if not phone.isdigit() or len(phone) != 10:
        return False, "Invalid phone number"

    return True, "Valid record"


# Load test cases from JSON file
def load_test_cases(file_path):

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            raise ValueError("JSON root must be an object")

        if "test_cases" not in data:
            raise ValueError("Missing test_cases key")

        if not isinstance(data["test_cases"], list):
            raise ValueError("test_cases must contain a list")

        return data["test_cases"]

    except FileNotFoundError:
        print("Error: Customer file not found.")

    except json.JSONDecodeError as error:
        print(f"Error: Invalid JSON format: {error}")

    except (OSError, ValueError) as error:
        print(f"Error: {error}")

    return None


# Detect duplicate records
def detect_duplicates(customers):

    seen_ids = {}
    seen_emails = {}
    seen_phones = {}

    duplicates = {
        "id": {},
        "email": {},
        "phone": {}
    }

    invalid_records = []

    for index, customer in enumerate(customers, start=1):

        is_valid, message = validate_customer(customer)

        if not is_valid:
            invalid_records.append({
                "record": index,
                "reason": message
            })
            continue

        customer_id = customer["id"]
        email = normalize_email(customer["email"])
        phone = normalize_phone(customer["phone"])

        # Check duplicate customer ID
        if customer_id in seen_ids:

            duplicates["id"].setdefault(
                customer_id, [seen_ids[customer_id]]
            )

            duplicates["id"][customer_id].append(index)

        else:
            seen_ids[customer_id] = index

        # Check duplicate email
        if email in seen_emails:

            duplicates["email"].setdefault(
                email, [seen_emails[email]]
            )

            duplicates["email"][email].append(index)

        else:
            seen_emails[email] = index

        # Check duplicate phone
        if phone in seen_phones:

            duplicates["phone"].setdefault(
                phone, [seen_phones[phone]]
            )

            duplicates["phone"][phone].append(index)

        else:
            seen_phones[phone] = index

    return duplicates, invalid_records


# Display duplicate report
def display_report(duplicates, invalid_records):

    print("\n========== DUPLICATE RECORD REPORT ==========")

    total_duplicate_groups = 0

    for field, records in duplicates.items():

        print(f"\nDuplicate {field.upper()}:")

        if not records:
            print("No duplicates found.")
            continue

        for value, indexes in records.items():

            print(f"{value} -> Records {indexes}")

            total_duplicate_groups += 1

    print("\nTotal duplicate groups:", total_duplicate_groups)

    print("\nInvalid Records:")

    if not invalid_records:
        print("No invalid records found.")

    else:
        for record in invalid_records:

            print(
                f"Record {record['record']}: "
                f"{record['reason']}"
            )

    print("\n==============================================")


# Handle invalid JSON syntax test case
def check_invalid_json(raw_json):

    print("\n========== JSON SYNTAX VALIDATION ==========")

    try:
        json.loads(raw_json)
        print("JSON syntax is valid.")

    except json.JSONDecodeError as error:
        print("Invalid JSON syntax detected.")
        print(f"Reason: {error.msg}")
        print(f"Line: {error.lineno}, Column: {error.colno}")

    print("==============================================")


# Process individual test cases
def process_test_case(test_case):

    case_number = test_case.get("case", "Unknown")
    description = test_case.get("description", "No description")

    print("\n\n")
    print("#" * 55)
    print(f"TEST CASE {case_number}: {description}")
    print("#" * 55)

    # Test Case 8: Invalid JSON syntax
    if "raw_json" in test_case:

        check_invalid_json(test_case["raw_json"])
        return

    customers = test_case.get("customers")

    if not isinstance(customers, list):
        print("Error: Customers must be a list.")
        return

    print("Total customer records:", len(customers))

    if not customers:
        print("\nCustomer list is empty. No duplicates to detect.")
        return

    # Detect duplicates
    duplicates, invalid_records = detect_duplicates(customers)

    # Generate report
    display_report(duplicates, invalid_records)


# Main function
def main():

    # Locate customers.json inside sample_data
    base_directory = Path(__file__).resolve().parent

    file_path = base_directory / "sample_data" / "customers.json"

    # Load all test cases
    test_cases = load_test_cases(file_path)

    if test_cases is None:
        return

    print("\nTOTAL TEST CASES:", len(test_cases))

    # Execute every test case
    for test_case in test_cases:

        if not isinstance(test_case, dict):
            print("Error: Invalid test case structure.")
            continue

        process_test_case(test_case)

    print("\n\n========== ALL TEST CASES COMPLETED ==========")


if __name__ == "__main__":
    main()
