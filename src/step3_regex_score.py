import re

print("=" * 50)
print("        PASSWORD STRENGTH CHECKER")
print("=" * 50)

password = input("Enter Password: ")

score = 0

if len(password) >= 8:
    print("✅ Length Check Passed")
    score += 1
else:
    print("❌ Password must be at least 8 characters")

if re.search(r"[A-Z]", password):
    print("✅ Uppercase Letter Found")
    score += 1
else:
    print("❌ Add at least one Uppercase Letter")

if re.search(r"[a-z]", password):
    print("✅ Lowercase Letter Found")
    score += 1
else:
    print("❌ Add at least one Lowercase Letter")

if re.search(r"\d", password):
    print("✅ Number Found")
    score += 1
else:
    print("❌ Add at least one Number")

if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
    print("✅ Special Character Found")
    score += 1
else:
    print("❌ Add at least one Special Character")

print("\nPassword Score:", score, "/5")