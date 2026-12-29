"""Automated evaluation harness for the LLM Phishing & URL Triage Agent."""

from __future__ import annotations

from agent import run_triage_agent

VALID_VERDICTS = {"SAFE", "SUSPICIOUS", "PHISHING"}

EVAL_CASES = [
    {"url": "https://github.com/balasainadendla/phishcatcher", "message": "Project repo.", "expected": "SAFE"},
        {"url": "https://docs.python.org/3/library/urllib.parse.html", "message": "Docs.", "expected": "SAFE"},
            {"url": "http://192.0.2.45/bank-login/verify", "message": "Urgent: verify your account within 24 hours or it will be suspended.", "expected": "PHISHING"},
                {"url": "http://secure-login.account-update.verify-bank.tk/signin", "message": "Click here to reset your password immediately.", "expected": "PHISHING"},
                    {"url": "http://service.example@untrusted-login.xyz/confirm", "message": "Confirm identity now to avoid suspension.", "expected": "PHISHING"},
                        {"url": "http://promo-deals.xyz/offers", "message": "Check out our weekend discounts.", "expected": "SUSPICIOUS"},
                            {"url": "https://portal.login.corp.example.com/update", "message": "Review your profile settings.", "expected": "SUSPICIOUS"},
                            ]


                            def run_eval() -> None:
                                passed = schema_ok = tool_grounded = 0
                                    for idx, case in enumerate(EVAL_CASES, start=1):
                                            res = run_triage_agent(case["url"], case["message"])
                                                    valid_schema = res.verdict in VALID_VERDICTS and 0 <= res.risk_score <= 100 and bool(res.reasoning.strip())
                                                            has_tools = "inspect_url_heuristics" in res.tool_observations and "analyze_message_urgency" in res.tool_observations
                                                                    is_correct = res.verdict == case["expected"]
                                                                            schema_ok += int(valid_schema)
                                                                                    tool_grounded += int(has_tools)
                                                                                            passed += int(is_correct)
                                                                                                    print(f"[{'PASS' if is_correct else 'FAIL'}] Case {idx}: expected={case['expected']:10s} got={res.verdict:10s} score={res.risk_score:3d} ({res.provider})")
                                                                                                    
                                                                                                        total = len(EVAL_CASES)
                                                                                                            print(f"\nAccuracy: {passed}/{total} | Schema: {schema_ok}/{total} | Tool Grounding: {tool_grounded}/{total}")
                                                                                                            
                                                                                                            
                                                                                                            if __name__ == "__main__":
                                                                                                                run_eval()
                                                                                                                
