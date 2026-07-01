import re

# Read input file
with open("input.txt", "r") as file:
    content = file.read()

# Extract email addresses
emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', content)

# Save emails to new file
with open("emails.txt", "w") as file:
    for email in emails:
        file.write(email + "\n")

print("=" * 40)
print("EMAIL EXTRACTION COMPLETED")
print("=" * 40)
print(f"Total Emails Found: {len(emails)}")
print("Results saved in emails.txt")