from datetime import datetime

def generateTestEmail(prefix: str = "test", domain: str = "test.test") -> str:
    """
    Return test email, example:
    test+20250930123456789012@test.test
    """
    ts = datetime.utcnow().strftime("%Y%m%d%H%M%S%f")
    return f"{prefix}+{ts}@{domain}"