# fix_the_parser.py

LINE = "09:02 FAILED user=Admin ip=192.0.2.7"

def get_time(line):
    """Return the time."""
    # semantic: time is 5 chars, not 4
    return line[0:5]

def get_user(line):
    """Return the user in lowercase."""
    start = line.find("user=") + 5
    end = line.find(" ", start)
    user = line[start:end]
    # semantic: lower() returns a new string, keep it
    user = user.lower()
    return user

def is_failed(line):
    """Return True if line reports a failed login."""
    # semantic: the log uses uppercase FAILED
    return "FAILED" in line

def hide_first(user):
    """Return user with first letter replaced by *."""
    # runtime: strings cannot be changed by index
    return "*" + user[1:]

print(f"Time: {get_time(LINE)}")
print(f"User: {get_user(LINE)}")
print(f"Failed: {is_failed(LINE)}")
print(f"Hidden: {hide_first('admin')}")
# runtime: len() is a function, not a method
print(f"Length: {len(LINE)}")