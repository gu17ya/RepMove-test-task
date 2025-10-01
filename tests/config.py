import os
from urllib.parse import urlparse, urlunparse
from dotenv import load_dotenv

load_dotenv()

ENV = os.getenv("ENV", "DEV")  # default DEV

URLS = {
    "DEV": os.getenv("BASE_URL_DEV"),
    "STAGING": os.getenv("BASE_URL_STAGING"),
    "PROD": os.getenv("BASE_URL_PROD"),
}

base = URLS.get(ENV)

# Provide sensible default for DEV if not set
if not base and ENV == "DEV":
    base = "https://dev-repmove-enterprise.web.app/"

# Normalize: ensure https for known web.app domains and trailing '/'
if base:
    parsed = urlparse(base)
    scheme = parsed.scheme or "https"
    netloc = parsed.netloc or parsed.path  # handle cases like 'dev-repmove-enterprise.web.app'
    path = parsed.path if parsed.netloc else ""  # if path held the host previously

    if netloc.endswith("web.app") and scheme != "https":
        scheme = "https"

    if not path.endswith("/"):
        path = (path + "/") if path else "/"

    base = urlunparse((scheme, netloc, path, "", "", ""))

BASE_URL = base