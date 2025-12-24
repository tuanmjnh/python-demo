import argparse

def main():
    parser = argparse.ArgumentParser(description="Demo script with multiple parameters")
    
    # Define parameters
    parser.add_argument("--host", help="Host to ping", default="google.com")
    parser.add_argument("--count", type=int, help="Number of pings", default=4)
    parser.add_argument("--timeout", type=int, help="Timeout in seconds", default=5)
    
    # Parse the arguments
    args = parser.parse_args()

    # Access parameters
    print(f"Host: {args.host}")
    print(f"Count: {args.count}")
    print(f"Timeout: {args.timeout}")

if __name__ == "__main__":
    main()

# python MultipleParameter.py --host google.com --count 10 --timeout 3
