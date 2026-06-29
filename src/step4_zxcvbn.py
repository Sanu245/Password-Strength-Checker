import re
from zxcvbn import zxcvbn

print("=" * 50)
print("        PASSWORD STRENGTH CHECKER")
print("=" * 50)

password = input("Enter Password: ")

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