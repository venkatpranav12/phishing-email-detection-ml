
import re

PHISHING_KEYWORDS = [
    "urgent",
    "verify your account",
    "click here",
    "password",
    "bank account",
    "suspended",
    "free prize",
    "claim now",
    "limited time",
    "update payment",
    "login immediately",
    "confirm your identity"
]

def extract_features(email_text):
    text = str(email_text).lower()

    # Count URLs
    urls = re.findall(r"https?://\S+|www\.\S+", text)
    url_count = len(urls)

    # Count suspicious keywords
    keyword_count = sum(
        1 for keyword in PHISHING_KEYWORDS
        if keyword in text
    )

    # Detect shortened URL services
    shorteners = [
        "bit.ly",
        "tinyurl.com",
        "t.co",
        "is.gd"
    ]

    shortener_count = sum(
        1 for url in urls
        if any(shortener in url for shortener in shorteners)
    )

    # Add extracted features as text tokens
    enhanced_text = (
        f"{text} "
        f"URL_COUNT_{min(url_count, 5)} "
        f"KEYWORD_COUNT_{min(keyword_count, 5)} "
        f"SHORTENER_COUNT_{min(shortener_count, 3)}"
    )

    return enhanced_text
