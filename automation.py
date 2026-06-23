import re

# Read the input file
with open("input.txt", "r") as file:
    data = file.read()

# Extract email addresses
emails = re.findall(
    r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
    data
)

# Save emails to a new file
with open("emails.txt", "w") as file:
    for email in emails:
        file.write(email + "\n")

# Display extracted emails
print("Extracted Email Addresses:")
for email in emails:
    print(email)

print("\nEmails have been saved to emails.txt")