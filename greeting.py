# LA1326-3: Trim whitespace and validate alphabetic user name input
def make_greeting(name):
    """Return a friendly greeting for a non-empty name."""
    cleaned_name = name.strip()

    if not cleaned_name:
        raise ValueError("Name cannot be empty.")

    return f"Hello, {cleaned_name}!"


if __name__ == "__main__":
    user_name = input("Enter your name: ")

    try:
        print(make_greeting(user_name))
    except ValueError as error:
        print(f"Error: {error}")
