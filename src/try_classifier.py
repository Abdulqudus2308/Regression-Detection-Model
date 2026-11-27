from classifier import classify_email


email_list = [
    "I was charged twice for my subscription this month.",
    "I can't log in, it says my password is wrong.",
    "asdfgh",
]

for email in email_list:
    result = classify_email(email)
    print(email)
    print(result.email_category)
    print(result.summary)
