import re

def check_password_strength(password):
    score = 0
    feedback = []

    # Check password length
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("❌ Password should be at least 8 characters long.")

    # Check uppercase letter
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("❌ Add at least one uppercase letter.")

    # Check lowercase letter
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("❌ Add at least one lowercase letter.")

    # Check digit
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("❌ Add at least one number.")

    # Check special character
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("❌ Add at least one special character.")

    # Display strength
    print("\nPassword Strength Result")
    print("-" * 30)

    if score == 5:
        print("🟢 Strength: Strong")
    elif score >= 3:
        print("🟡 Strength: Moderate")
    else:
        print("🔴 Strength: Weak")

    print(f"Score: {score}/5")

    if feedback:
        print("\nSuggestions:")
        for item in feedback:
            print(item)
    else:
        print("\n✅ Excellent! Your password is secure.")


# Main Program
password = input("Enter your password: ")
check_password_strength(password)