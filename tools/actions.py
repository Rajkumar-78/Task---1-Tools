"""Mock write/send tools. They only return previews; no real email or CRM mutation occurs."""
DESCRIPTION_EMAIL = "Create an email draft preview for human review; does not send email."
EMAIL_SCHEMA = {"type":"object","properties":{"to":{"type":"string"},"subject":{"type":"string"},"body":{"type":"string"}},
                "required":["to","subject","body"],"additionalProperties":False}
DESCRIPTION_CRM = "Create a mock CRM update proposal for human review; does not change a real CRM."
CRM_SCHEMA = {"type":"object","properties":{"customer_id":{"type":"string"},"field":{"type":"string","enum":["status","notes"]},"value":{"type":"string"}},
              "required":["customer_id","field","value"],"additionalProperties":False}
RISK_EMAIL = "high (send action; approval required)"
RISK_CRM = "high (write action; approval required)"

def draft_email(to: str, subject: str, body: str):
    if not all(x.strip() for x in (to, subject, body)):
        raise ValueError("to, subject and body are required")
    return {"status":"draft_created", "to":to, "subject":subject, "body":body, "sent":False}

def update_crm(customer_id: str, field: str, value: str):
    if not customer_id.strip() or field not in {"status", "notes"} or not value.strip():
        raise ValueError("Invalid CRM update")
    return {"status":"approval_proposal_created", "customer_id":customer_id, "field":field, "value":value, "written":False}
