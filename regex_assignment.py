# Session 11 - Regular Expressions Assignment
# Make sure Python is installed before running this file

import re

# -------------------------------
# 1. Find all emails in text
# -------------------------------
def find_emails(text):
    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]+'
    return re.findall(pattern, text)


# -------------------------------
# 2. Extract phone numbers
# -------------------------------
def find_phone_numbers(text):
    pattern = r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
    return re.findall(pattern, text)


# -------------------------------
# 3. Replace all digits with '*'
# -------------------------------
def replace_digits(text):
    return re.sub(r'\d', '*', text)


# -------------------------------
# 4. Check if string starts with a word
# -------------------------------
def starts_with_word(text, word):
    pattern = r'^' + word
    return bool(re.match(pattern, text))


# -------------------------------
# 5. Extract all words from text
# -------------------------------
def extract_words(text):
    return re.findall(r'\b\w+\b', text)


# -------------------------------
# 6. Validate date (MM/DD/YYYY)
# -------------------------------
def validate_date(date):
    pattern = r'^(0[1-9]|1[0-2])/(0[1-9]|[12]\d|3[01])/\d{4}$'
    return bool(re.match(pattern, date))


# -------------------------------
# 7. Count number of vowels
# -------------------------------
def count_vowels(text):
    return len(re.findall(r'[aeiouAEIOU]', text))


# -------------------------------
# 8. Extract hashtags
# -------------------------------
def extract_hashtags(text):
    return re.findall(r'#\w+', text)


# -------------------------------
# MAIN PROGRAM (Test Cases)
# -------------------------------
if __name__ == "__main__":
    sample_text = """
    Contact us at test@example.com or support123@gmail.com.
    Call us at 123-456-7890 or (987) 654-3210.
    Today's date is 04/05/2026.
    #python #coding #regex
    """

    print("Emails:", find_emails(sample_text))
    print("Phone Numbers:", find_phone_numbers(sample_text))
    print("Digits Replaced:", replace_digits(sample_text))
    print("Starts with 'Contact':", starts_with_word(sample_text.strip(), "Contact"))
    print("Words:", extract_words(sample_text))
    print("Valid Date (04/05/2026):", validate_date("04/05/2026"))
    print("Vowel Count:", count_vowels(sample_text))
    print("Hashtags:", extract_hashtags(sample_text))
