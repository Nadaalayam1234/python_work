# Track indicators of compromise (IOCs) in a login log.
ALERT_LIMIT = 3
LOG = [
    ("09:01", "OK", "sara", "192.0.2.5"),
    ("09:02", "FAILED", "admin", "192.0.2.7"),
    ("09:03", "FAILED", "root", "192.0.2.7"),
    ("09:04", "FAILED", "admin", "203.0.113.9"),
    ("09:05", "OK", "omar", "198.51.100.4"),
    ("09:06", "FAILED", "admin", "192.0.2.7"),
    ("09:07", "FAILED", "sara", "198.51.100.4"),
    ("09:08", "OK", "lina", "192.0.2.5"),
    ("09:09", "FAILED", "root", "203.0.113.9"),
    ("09:10", "FAILED", "guest", "192.0.2.7"),
]
BLOCKLIST = {"203.0.113.9", "198.51.100.66"}
watchlist = set()

def failed_events():
    """Return the FAILED tuples of LOG."""
    return [event for event in LOG if event[1] == "FAILED"]

def count_by_ip(events):
    """Return a dictionary: IP -> number of events."""
    counts = {}
    for event in events:
        ip = event[3]
        counts[ip] = counts.get(ip, 0) + 1
    return counts

def users_of(events):
    """Return the user names in events."""
    return {event[2] for event in events}

def group_by_user(events):
    """Return a dictionary: user -> list of IPs."""
    grouped = {}
    for event in events:
        user = event[2].lower()
        ip = event[3]
        if user not in grouped:
            grouped[user] = []
        grouped[user].append(ip)
    return grouped

def top_ip(counts):
    """Return the IP with the largest count (sorted order, first wins a tie)."""
    best_ip = None
    best_count = -1
    for ip in sorted(counts):
        if counts[ip] > best_count:
            best_ip = ip
            best_count = counts[ip]
    return (best_ip, best_count)

def show_summary():
    """Show Menu 1 and 2: totals, failures per IP with ALERT, then Top."""
    failed = failed_events()
    print(f"Events: {len(LOG)}")
    print(f"Failed: {len(failed)}")
    print(f"Unique IPs: {len({event[3] for event in LOG})}")
    print(f"Users with failures: {', '.join(sorted(users_of(failed)))}")

def show_counts():
    """Show failures per IP with ALERT at ALERT_LIMIT or more, then Top."""
    counts = count_by_ip(failed_events())
    for ip in sorted(counts):
        if counts[ip] >= ALERT_LIMIT:
            print(f"{ip}: {counts[ip]} ALERT")
        else:
            print(f"{ip}: {counts[ip]}")
    ip, count = top_ip(counts)
    print(f"Top: {ip} ({count})")

def show_user(user):
    """Show one user's failures and IPs."""
    failed = failed_events()
    grouped = group_by_user(failed)
    key = user.lower()
    if key not in grouped:
        print(f"No failures for {user}.")
        return
    ips = grouped[key]
    unique_ips = sorted(set(ips))
    print(f"{key}: {len(ips)} failures from {', '.join(unique_ips)}")

def show_blocked():
    """Show block-listed IPs seen in LOG."""
    seen = sorted({event[3] for event in LOG} & BLOCKLIST)
    print(f"Block-listed IPs seen: {', '.join(seen)}")

def watch(ip):
    """Add to watchlist (or Already watched.), then the watchlist."""
    if ip in watchlist:
        print("Already watched.")
    else:
        watchlist.add(ip)
        count = sum(1 for event in LOG if event[3] == ip)
        print(f"Watching {ip}: {count} events")
    print(f"Watchlist: {', '.join(sorted(watchlist))}")

def show_menu():
    """Print the menu once."""
    print("IOC TRACKER")
    print("1. Summary")
    print("2. Failures by IP")
    print("3. Look up a user")
    print("4. Block-list check")
    print("5. Watch an IP")
    print("q. Quit")

def main():
    """Show the menu once. Then ask Choice, strip and lower it, until q."""
    show_menu()
    while True:
        choice = input("Choice: ").strip().lower()
        if choice == "1":
            show_summary()
        elif choice == "2":
            show_counts()
        elif choice == "3":
            user = input("User: ")
            show_user(user)
        elif choice == "4":
            show_blocked()
        elif choice == "5":
            ip = input("IP: ")
            watch(ip)
        elif choice == "q":
            print("Bye.")
            break
        else:
            print("Unknown choice.")

main()