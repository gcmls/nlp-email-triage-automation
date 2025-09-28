SAFE_FOOTER = (
    "If this doesn't solve the issue, reply to this email and our team will assist further."
)

TEMPLATES = {
    "billing": "Thanks for reaching out about billing. We've noted your request. {extra}",
    "support": "Sorry you're having trouble. We've logged this for support. {extra}",
    "sales": "Thanks for your interest! Our team will follow up with options. {extra}",
}

def suggest_reply(intent: str, entities: dict) -> str:
    extra = ""
    if inv := entities.get("invoice_id"):
        extra += f" Reference invoice: {inv}."
    if oid := entities.get("order_id"):
        extra += f" Order: {oid}."
    return TEMPLATES.get(intent, TEMPLATES["support"]).format(extra=extra) + " " + SAFE_FOOTER
