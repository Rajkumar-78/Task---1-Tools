from .sales import query_sales_db, DESCRIPTION as SALES_DESC, JSON_SCHEMA as SALES_SCHEMA, RISK as SALES_RISK
from .knowledge import search_knowledge_base, DESCRIPTION as KB_DESC, JSON_SCHEMA as KB_SCHEMA, RISK as KB_RISK
from .actions import draft_email, update_crm, DESCRIPTION_EMAIL, EMAIL_SCHEMA, DESCRIPTION_CRM, CRM_SCHEMA, RISK_EMAIL, RISK_CRM
from .report import generate_report, DESCRIPTION as REPORT_DESC, JSON_SCHEMA as REPORT_SCHEMA, RISK as REPORT_RISK
from .live import fetch_live_data, DESCRIPTION as LIVE_DESC, JSON_SCHEMA as LIVE_SCHEMA, RISK as LIVE_RISK

TOOL_SPECS = [
 {"name":"query_sales_db","description":SALES_DESC,"risk":SALES_RISK,"parameters":SALES_SCHEMA,"function":query_sales_db},
 {"name":"search_knowledge_base","description":KB_DESC,"risk":KB_RISK,"parameters":KB_SCHEMA,"function":search_knowledge_base},
 {"name":"draft_email","description":DESCRIPTION_EMAIL,"risk":RISK_EMAIL,"parameters":EMAIL_SCHEMA,"function":draft_email},
 {"name":"update_crm","description":DESCRIPTION_CRM,"risk":RISK_CRM,"parameters":CRM_SCHEMA,"function":update_crm},
 {"name":"generate_report","description":REPORT_DESC,"risk":REPORT_RISK,"parameters":REPORT_SCHEMA,"function":generate_report},
 {"name":"fetch_live_data","description":LIVE_DESC,"risk":LIVE_RISK,"parameters":LIVE_SCHEMA,"function":fetch_live_data},
]
