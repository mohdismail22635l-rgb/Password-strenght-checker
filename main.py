import re
import math
import hashlib

print("===== Password Strength Analyzer =====")

def calculate_entropy(password):
    pool = 0
    
    if re.search(r'[a-z]', password):
        pool += 26
    if re.search(r'[A-Z]', password):
        pool += 26
    if re.search(r'[0-9]', password):
        pool += 10
    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        pool += 32

    if pool == 0:
        return 0

    entropy = len(password) * math.log2(pool)
    return round(entropy, 2)


def check_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if re.search(r'[a-z]', password):
        score += 1
    if re.search(r'[A-Z]', password):
        score += 1
    if re.search(r'[0-9]', password):
        score += 1
    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        score += 1

    if score <= 2:
        return "Weak"
    elif score == 3 or score == 4:
        return "Medium"
    else:
        return "Strong"


def generate_hash(password):
    return hashlib.sha256(password.encode()).hexdigest()

def check_common(password):
    with open("common_passwords.txt", "r") as file:
        common = file.read().splitlines()
    return password in common

    if check_common(password):
       print("⚠️ This password is very common!")


if __name__ == "__main__":
    password = input("Enter your password: ")

    strength = check_strength(password)
    entropy = calculate_entropy(password)
    hash_value = generate_hash(password)

    print("\n--- RESULT ---")
    print("Strength:", strength)
    print("Entropy:", entropy)
    print("SHA256 Hash:", hash_value)
    
    print("\n===== RESULT =====")
     
def give_suggestions(password):
    suggestions = []

    if len(password) < 8:
        suggestions.append("Increase length to at least 8 characters.")
    if not re.search(r'[A-Z]', password):
        suggestions.append("Add at least one uppercase letter.")
    if not re.search(r'[a-z]', password):
        suggestions.append("Add at least one lowercase letter.")
    if not re.search(r'[0-9]', password):
        suggestions.append("Add at least one number.")
    if not re.search(r'[!@#$%^&*(),.?\":{}|<>]', password):
        suggestions.append("Add at least one special character.")

    return suggestions

suggestions = give_suggestions(password)

if suggestions:
    print("\nSuggestions:")
    for s in suggestions:
        print("-", s)


    
