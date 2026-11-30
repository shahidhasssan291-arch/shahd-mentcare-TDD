def validate_email(email):
    if email.count("@") != 1 or " " in email:
        return False

    username, domain = email.split("@")

    return bool(
        username
        and domain
        and "." in domain
    )
