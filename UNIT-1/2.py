'''Accept a multi-word paragraph and a candidate password. Using string slicing and built-in string methods, 
generate a report showing: word/sentence count, character breakdown (uppercase, lowercase, digits, special 
symbols, spaces), palindrome words, reversed words, and a masked preview (e.g., email/phone masking). 
Evaluate the password against 5 security rules (length ≥ 10, mixed case, digit, symbol, no spaces) and 
assign a strength score out of 5.'''


# Paragraph Analyzer and Password Security Checker

# Accept paragraph and password
paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")

# 1. Word and Sentence Count
words = paragraph.split()
sentences = paragraph.count('.') + paragraph.count('!') + paragraph.count('?')

print("\n===== TEXT ANALYSIS REPORT =====")
print("Total Words:", len(words))
print("Total Sentences:", sentences)
print("Total Characters:", len(paragraph))

# 2. Character Breakdown
uppercase = 0
lowercase = 0
digits = 0
spaces = 0
special = 0

for ch in paragraph:
    if ch.isupper():
        uppercase += 1
    elif ch.islower():
        lowercase += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

print("\n===== CHARACTER BREAKDOWN =====")
print("Uppercase Letters:", uppercase)
print("Lowercase Letters:", lowercase)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

# 3. Palindrome Words
print("\n===== PALINDROME WORDS =====")

palindrome = []

for word in words:
    clean_word = word.strip(".,!?;:").lower()

    if len(clean_word) > 1 and clean_word == clean_word[::-1]:
        palindrome.append(clean_word)

if len(palindrome) > 0:
    print("Palindrome Words:", palindrome)
else:
    print("No palindrome words found.")

# 4. Reverse Each Word
print("\n===== REVERSED WORDS =====")

for word in words:
    print(word[::-1], end=" ")

print()

# 5. Masked Preview
print("\n===== MASKED PREVIEW =====")

# Mask email if present
email_found = False

for word in words:
    if "@" in word:
        email = word.strip(".,!?;:")
        parts = email.split("@")

        if len(parts) == 2:
            username = parts[0]
            domain = parts[1]

            if len(username) > 2:
                masked = username[:2] + "*" * (len(username) - 2)
            else:
                masked = "*" * len(username)

            print("Masked Email:", masked + "@" + domain)
            email_found = True
            break

if not email_found:
    print("No email address found in paragraph.")

# Mask phone number if present
phone_found = False

for word in words:
    number = word.strip(".,!?;:()-")

    if number.isdigit() and len(number) == 10:
        print("Masked Phone:", "******" + number[-4:])
        phone_found = True
        break

if not phone_found:
    print("No 10-digit phone number found.")

# 6. Password Security Check
print("\n===== PASSWORD SECURITY REPORT =====")

score = 0

# Rule 1: Length >= 10
if len(password) >= 10:
    print("1. Length >= 10: PASS")
    score += 1
else:
    print("1. Length >= 10: FAIL")

# Rule 2: Mixed case
if any(ch.isupper() for ch in password) and any(ch.islower() for ch in password):
    print("2. Mixed Case: PASS")
    score += 1
else:
    print("2. Mixed Case: FAIL")

# Rule 3: Contains a digit
if any(ch.isdigit() for ch in password):
    print("3. Contains Digit: PASS")
    score += 1
else:
    print("3. Contains Digit: FAIL")

# Rule 4: Contains a special symbol
if any(not ch.isalnum() and not ch.isspace() for ch in password):
    print("4. Contains Symbol: PASS")
    score += 1
else:
    print("4. Contains Symbol: FAIL")

# Rule 5: No spaces
if not any(ch.isspace() for ch in password):
    print("5. No Spaces: PASS")
    score += 1
else:
    print("5. No Spaces: FAIL")

# Final Password Strength
print("\nPassword Strength:", score, "/ 5")

if score == 5:
    print("Strength: Very Strong")
elif score >= 3:
    print("Strength: Moderate")
else:
    print("Strength: Weak")
