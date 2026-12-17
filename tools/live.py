import requests
DESCRIPTION = "Fetch the latest public exchange rate for a currency pair."
JSON_SCHEMA = {"type":"object","properties":{"base":{"type":"string","pattern":"^[A-Z]{3}$"},
               "target":{"type":"string","pattern":"^[A-Z]{3}$"}},
               "required":["base","target"],"additionalProperties":False}
RISK = "low (public read-only API)"

def fetch_live_data(base: str, target: str, http=requests):
    base, target = base.upper(), target.upper()
    if len(base) != 3 or len(target) != 3 or not base.isalpha() or not target.isalpha():
        raise ValueError("Use three-letter currency codes")
    response = http.get(f"https://open.er-api.com/v6/latest/{base}", timeout=10)
    response.raise_for_status()
    payload = response.json()
    rate = payload.get("rates", {}).get(target)
    if rate is None:
        raise ValueError("Currency pair not found")
    return {"base":base, "target":target, "rate":rate, "provider":"open.er-api.com"}
