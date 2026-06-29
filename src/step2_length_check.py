print("=" * 50)
print("     PASSWORD STRENGTH CHECKER")
print("=" * 50)

password = input("Enter your password: ")

length = len(password)

print("\nPassword:", password)
print("Password Length:", length)

if length >= 8:
    print("✅ Password length is Good.")
else:
    print("❌ Password should be at least 8 characters long.")