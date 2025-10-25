# Simple input and greeting
def main():
    name = input("Enter your name: ").strip()
    if not name:
        name = "there"
    print(f"Namaste, {name}!")

if __name__ == "__main__":
    main()