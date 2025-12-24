def get_user_params():
    params = {
        "host": "google.com",
        "count": 4,
        "timeout": 5
    }

    options = list(params.keys())

    print("Available parameters to set:")
    for idx, key in enumerate(options, start=1):
        print(f"{idx}. {key} (default: {params[key]})")

    selections = input("Enter the numbers of the parameters you want to set (e.g. 1 3): ")
    indexes = [int(i) for i in selections.split() if i.isdigit()]

    for i in indexes:
        if 1 <= i <= len(options):
            key = options[i - 1]
            value = input(f"Enter value for '{key}': ")
            if key in ["count", "timeout"]:
                value = int(value)
            params[key] = value

    return params


def main():
    user_params = get_user_params()
    print("\nFinal parameters:")
    for k, v in user_params.items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    main()
