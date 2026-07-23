import re

def validate_username(username: str) -> tuple[bool, str]:
    """
    Validates username:
    - Must be at least 5 characters long
    """
    if len(username.strip()) < 5:
        return False, "Username must be at least 5 characters long."
    return True, ""

def validate_password(password: str) -> tuple[bool, str]:
    """
    Validates password:
    - Must be at least 8 characters long
    - Must include uppercase, lowercase, digit, and special character
    """
    if len(password) < 8:
        return False, "Password must be at least 8 characters long."
    if not re.search(r"[A-Z]", password):
        return False, "Password must contain at least one uppercase letter."
    if not re.search(r"[a-z]", password):
        return False, "Password must contain at least one lowercase letter."
    if not re.search(r"[0-9]", password):
        return False, "Password must contain at least one digit."
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False, "Password must contain at least one special character (!@#$%^&*...)."
    return True, ""