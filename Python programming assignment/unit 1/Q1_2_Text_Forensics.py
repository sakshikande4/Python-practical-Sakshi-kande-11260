
# Question: 1.2

import re

# Accept paragraph and password
text = input("Enter a paragraph: ")
password = input("Enter a password: ")

# Word and sentence count
words = text.split()
sentences = [s for s in re.split(r'[.!?]+', text) if s.strip()]

print("\n===== TEXT REPORT =====")

print("Word Count:", len(words))
print("Sentence Count:", len(sentences))

# Character breakdown
upper = lower = digits = spaces = special = 0

for ch in text:

    if ch.isupper():
        upper += 1

    elif ch.islower():
        lower += 1

    elif ch.isdigit():
        digits += 1

    elif ch.isspace():
        spaces += 1

    else:
        special += 1

print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Spaces:", spaces)
print("Special Symbols:", special)

# Palindrome words
palindromes = []

for word in words:
    clean = word.strip(".,!?;:").lower()

    if len(clean) > 1 and clean == clean[::-1]:
        palindromes.append(clean)

print("Palindrome Words:", palindromes)

# Reverse words
reversed_words = [word[::-1] for word in words]

print("Reversed Words:", reversed_words)

# Mask email and phone numbers
def mask_email(match):
    email = match.group()
    local, domain = email.split("@", 1)
    return local[:1] + "*" * max(1, len(local) - 1) + "@" + domain

def mask_phone(match):
    phone = match.group()
    return phone[:2] + "*" * (len(phone) - 4) + phone[-2:]

masked = re.sub(
    r'\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b',
    mask_email,
    text
)

masked = re.sub(
    r'(?<!\w)\d{10}(?!\w)',
    mask_phone,
    masked
)

print("Masked Preview:", masked)

# Password Validation
print("\n===== PASSWORD SECURITY =====")

score = 0

if len(password) >= 10:
    print("Length: Passed")
    score += 1
else:
    print("Length: Failed")

if any(ch.isupper() for ch in password) and any(ch.islower() for ch in password):
    print("Mixed Case: Passed")
    score += 1
else:
    print("Mixed Case: Failed")

if any(ch.isdigit() for ch in password):
    print("Digit: Passed")
    score += 1
else:
    print("Digit: Failed")

if any(not ch.isalnum() and not ch.isspace() for ch in password):
    print("Symbol: Passed")
    score += 1
else:
    print("Symbol: Failed")

if not any(ch.isspace() for ch in password):
    print("No Spaces: Passed")
    score += 1
else:
    print("No Spaces: Failed")

print("\nPassword Strength:", score, "/ 5")

if score == 5:
    print("Strong Password")
elif score >= 3:
    print("Medium Password")
else:
    print("Weak Password")