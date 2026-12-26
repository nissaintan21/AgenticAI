from datetime import date, timedelta
from app.agent.guardrails import evaluate_booking_guardrail


def test_booking_within_7_days():
    member = {"fine_amount": 0}
    target_date = (date.today() + timedelta(days=5)).isoformat()
    need_hitl, reason = evaluate_booking_guardrail(member, 9, 11, target_date)
    assert need_hitl is False
    assert reason == ""


def test_booking_over_7_days_triggers_hitl():
    member = {"fine_amount": 0}
    target_date = (date.today() + timedelta(days=10)).isoformat()
    need_hitl, reason = evaluate_booking_guardrail(member, 9, 11, target_date)
    assert need_hitl is True
    assert "melebihi batas 7 hari" in reason