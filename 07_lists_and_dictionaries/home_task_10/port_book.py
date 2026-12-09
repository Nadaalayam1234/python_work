SERVICES = {22: "ssh", 25: "smtp", 53: "dns", 80: "http", 443: "https"}

def describe(port):
    """Return the service name, or unknown."""
    return SERVICES.get(port, "unknown")

def main():
    """Ask for ports until done and print known/unknown lists."""
    known = []
    unknown_ports = []
    while True:
        text = input("Port (or done): ")
        if text == "done":
            break
        if not text.isdigit():
            print("Not a number.")
            continue
        port = int(text)
        name = describe(port)
        print(f"{port}: {name}")
        if name == "unknown":
            unknown_ports.append(port)
        else:
            known.append(port)

    print(f"Known: {len(known)}, Unknown: {len(unknown_ports)}")
    print(f"Unknown ports: {sorted(unknown_ports)}")

main()