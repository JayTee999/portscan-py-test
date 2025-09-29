import hashlib

def sha256_hash(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()

def main():
    print("=== Cybersecurity Hash Playground ===")
    print("Type any text and see its SHA-256 hash.\n")
    while True:
        user_input = input("Enter text (or type 'exit' to quit): ")
        if user_input.lower() == 'exit':
            print("Goodbye!")
            break
        hash_value = sha256_hash(user_input)
        print(f"SHA-256 Hash:\n{hash_value}\n")

if __name__ == "__main__":
    main()