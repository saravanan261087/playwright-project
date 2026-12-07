def generate_emails():

    count = 1

    while True:

        yield f"user{count}@test.com"

        count += 1

emails = generate_emails()

print(next(emails))
print(next(emails))
print(next(emails))
