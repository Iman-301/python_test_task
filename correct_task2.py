import re

def count_valid_emails(emails):
    """Count valid email addresses in a list."""
    if not isinstance(emails, list):
        return 0
    
    # Standard email regex (simplified RFC 5322)
    email_pattern = re.compile(
        r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    )
    
    valid_count = 0
    
    for email in emails:
        if not isinstance(email, str):
            continue  # Skip non-string entries
        
        email = email.strip()
        if email and email_pattern.match(email):
            valid_count += 1
    
    return valid_count