import re
import random
import string
import csv
from zxcvbn import zxcvbn


print("=" * 50)
print("        PASSWORD STRENGTH CHECKER")
print("=" * 50)

# Password Generator Option
choice = input("Do you want to generate a strong password? (yes/no): ").lower()

if choice == "yes":
    characters = string.ascii_letters + string.digits + string.punctuation
    password = "".join(random.choice(characters) for _ in range(12))
    print("\nGenerated Password:", password)
else:
    password = input("Enter Password: ")

# Load common passwords
try:
    with open("../common_passwords.txt", "r") as file:
        common_passwords = file.read().splitlines()

    if password.lower() in common_passwords:
        print("\n⚠️ WARNING: This is a commonly used password!")
        print("Please choose a stronger password.\n")

except FileNotFoundError:
    print("\ncommon_passwords.txt file not found!")

score = 0

# Length Check
if len(password) >= 8:
    print("✅ Length Check Passed")
    score += 1
else:
    print("❌ Password must be at least 8 characters")

# Uppercase Check
if re.search(r"[A-Z]", password):
    print("✅ Uppercase Letter Found")
    score += 1
else:
    print("❌ Add at least one Uppercase Letter")

# Lowercase Check
if re.search(r"[a-z]", password):
    print("✅ Lowercase Letter Found")
    score += 1
else:
    print("❌ Add at least one Lowercase Letter")

# Number Check
if re.search(r"\d", password):
    print("✅ Number Found")
    score += 1
else:
    print("❌ Add at least one Number")

# Special Character Check
if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
    print("✅ Special Character Found")
    score += 1
else:
    print("❌ Add at least one Special Character")

print("\n" + "=" * 50)
print("Password Score:", score, "/5")

if score == 5:
    print("🟢 Password Strength: Very Strong")
elif score == 4:
    print("🟢 Password Strength: Strong")
elif score == 3:
    print("🟡 Password Strength: Medium")
elif score == 2:
    print("🟠 Password Strength: Weak")
else:
    print("🔴 Password Strength: Very Weak")

# ZXCVBN Analysis
result = zxcvbn(password)

print("\n" + "=" * 50)
print("ZXCVBN ANALYSIS")
print("=" * 50)

print("Score (0-4):", result["score"])
print(
    "Estimated Crack Time:",
    result["crack_times_display"]["offline_slow_hashing_1e4_per_second"]
)

feedback = result["feedback"]

if feedback["warning"]:
    print("Warning:", feedback["warning"])

if feedback["suggestions"]:
    print("Suggestions:")
    for suggestion in feedback["suggestions"]:
        print("-", suggestion)

print("\nSaving result to CSV...")

with open("../password_history.csv", "a", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        password,
        score,
        result["score"],
        result["crack_times_display"]["offline_slow_hashing_1e4_per_second"]
    ])

print("✅ Result saved successfully!")