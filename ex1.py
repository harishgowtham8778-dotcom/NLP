import re

# Function to detect word patterns
def detect_word_pattern(pattern, text):
    matches = re.findall(pattern, text)

    if matches:
        print("Word patterns detected:")
        for match in matches:
            print(match)
    else:
        print("No word patterns detected")


# Sample Inputs
sample_inputs = [
    (r"\b\w{4}\b", "The cat sat on the mat"),
    (r"\b\d{4}\b", "The year is 2025 and last year was 2004"),
    (r"\b[a-zA-Z]{5}\b", "Hello world from python"),
    (r"\b\w+ing\b", "Running and walking are good")
]

# Loop through patterns
for pattern, text in sample_inputs:
    print("Pattern:", pattern)
    print("Text:", text)
    detect_word_pattern(pattern, text)
    print("-" * 40)