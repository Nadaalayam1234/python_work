EVENTS = [("sara", "OK"), ("admin", "FAILED"), ("root", "FAILED"),
          ("admin", "FAILED"), ("sara", "FAILED"), ("admin", "OK"),
          ("omar", "OK")]

def count_failures(events):
    """Return a dictionary: user -> number of failed logins."""
    # runtime: the counter must start before the loop
    counts = {}
    for user, status in events:
        if status == "FAILED":
            # runtime: use get() so a new user does not cause KeyError
            counts[user] = counts.get(user, 0) + 1
    return counts

def locked_users(counts, limit=2):
    """Return a sorted list of users with at least limit failures."""
    locked = []
    for user in counts:
        # semantic: at least limit means >= , not >
        if counts[user] >= limit:
            locked.append(user)
    # semantic: sort() returns None, so sort then return
    locked.sort()
    return locked

def all_users(events):
    """Return the set of every user in events."""
    users = set()
    for event in events:
        # semantic: user is at index 0, status is at index 1
        users.add(event[0])
    return users

counts = count_failures(EVENTS)
users = all_users(EVENTS)
for user in sorted(counts):
    print(f"{user}: {counts[user]} failed")
print("Locked:", ", ".join(locked_users(counts)))
print("Users:", len(users))
print("Never failed:", ", ".join(sorted(users - set(counts))))