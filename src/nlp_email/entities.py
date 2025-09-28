import regex as re

INVOICE = re.compile(r"(?:(?:INV|Invoice)[-\s:]*)?(\d{3,6})", re.I)
ORDER = re.compile(r"ORD[-\s:]*(\d{3,8})", re.I)
DATE = re.compile(r"(\b\d{4}-\d{2}-\d{2}\b|\b\d{1,2}/\d{1,2}/\d{2,4}\b)")

def extract_entities(text: str) -> dict:
    ents = {}
    if m := INVOICE.search(text):
        ents["invoice_id"] = m.group(1)
    if m := ORDER.search(text):
        ents["order_id"] = m.group(1)
    if m := DATE.search(text):
        ents["date"] = m.group(1)
    return ents
