# username_policy.py
MIN_LENGTH = 3
MAX_LENGTH = 12

def clean(username):
    """Return username stripped and in lowercase."""
    return username.strip().lower()

def bad_character(username):
    """Return first bad character, or '' if all are ok."""
    for ch in username:
        if not (ch.isalpha() or ch.isdigit() or ch == "_"):
            return ch
    return ""

def policy_problem(username):
    """Return first problem, or empty string if ok."""
    if len(username) < MIN_LENGTH or len(username) > MAX_LENGTH:
        return "length must be 3 to 12."
    if not username[0].isalpha():
        return "it must start with a letter."
    bad = bad_character(username)
    if bad != "":
        return f"the character {bad} is not allowed."
    return ""

def main():
    username = clean(input("New username: "))
    problem = policy_problem(username)
    if problem == "":
        print(f"Accepted [{username}].")
    else:
        print(f"Rejected [{username}]: {problem}")

main()