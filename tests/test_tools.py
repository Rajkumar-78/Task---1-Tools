from tools.knowledge import search_knowledge_base
from tools.actions import draft_email, update_crm
from tools.report import generate_report
from tools.live import fetch_live_data
from tools.sales import query_sales_db

def test_sales_rejects_unknown_template():
    try:
        query_sales_db("DROP TABLE sales", "2026-01-01", "2026-02-01")
        assert False
    except ValueError:
        assert True

def test_knowledge_search():
    assert search_knowledge_base("leave policy")

def test_email_is_only_a_draft():
    result = draft_email("head@example.com", "Sales", "Report attached")
    assert result["sent"] is False

def test_crm_is_only_a_proposal():
    assert update_crm("C-1", "status", "active")["written"] is False

def test_report():
    assert generate_report("Monthly", [{"sales": 10}])["item_count"] == 1

def test_live_data_with_fake_http():
    class Response:
        def raise_for_status(self): pass
        def json(self): return {"rates":{"INR":83.2}}
    class Fake:
        def get(self, url, timeout): return Response()
    assert fetch_live_data("USD", "INR", Fake())["rate"] == 83.2
