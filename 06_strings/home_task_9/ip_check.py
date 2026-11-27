# ip_check.py

def is_valid_part(part):
    """Return True if part is digits and <= 255."""
    return part.isdigit() and int(part) <= 255

def ip_problem(address):
    """Return first problem, or empty string if ok."""
    if address.count(".") != 3:
        return "Invalid: it needs exactly 3 dots."

    parts = address.split(".")
    for part in parts:
        if part == "":
            return "Invalid: a part is empty."
        if not is_valid_part(part):
            return f"Invalid: {part} is not a number from 0 to 255."
    return ""

def main():
    address = input("IPv4 address: ").strip()
    problem = ip_problem(address)
    if problem == "":
        print(f"{address} is valid.")
    else:
        print(problem)

main()