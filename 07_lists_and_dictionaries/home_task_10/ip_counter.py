def count_ips(ips):
    """Return a dictionary: IP -> how many times it appears."""
    counts = {}
    for ip in ips:
        counts[ip] = counts.get(ip, 0) + 1
    return counts

def most_frequent(counts):
    """Return a tuple (ip, count) for the most frequent IP."""
    # نفحص المفاتيح مرتبة، وعند التعادل نحافظ على الأول
    # لذلك نستخدم > فقط وليس >=
    best_ip = None
    best_count = -1
    for ip in sorted(counts):
        if counts[ip] > best_count:
            best_ip = ip
            best_count = counts[ip]
    return (best_ip, best_count)

def main():
    """Ask for IP addresses and print the summary."""
    text = input("IP addresses: ")
    ips = text.split()
    if not ips:
        print("No addresses.")
        return

    counts = count_ips(ips)
    print(f"Total: {len(ips)}")
    print(f"Unique: {len(counts)}")
    for ip in sorted(counts):
        print(f"{ip}: {counts[ip]}")
    ip, count = most_frequent(counts)
    print(f"Most frequent: {ip} ({count})")

main()