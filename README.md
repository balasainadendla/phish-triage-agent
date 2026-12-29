# PhishTriage Agent — LLM-Powered Phishing & URL Triage

A lightweight, tool-augmented LLM security agent that inspects suspicious URLs and accompanying messages, grounds its reasoning in deterministic security tools, and outputs structured JSON verdicts (`SAFE`, `SUSPICIOUS`, `PHISHING`) with an automated evaluation suite.

## Architecture

1. **Deterministic Tools (`agent.py`)**
   - `inspect_url_heuristics`: Parses URLs (`urllib.parse`) to flag raw IP hosts, `@` obfuscation, non-HTTPS schemes, deep subdomain chains, high-risk TLDs, and phishing keywords.
   - `analyze_message_urgency`: Extracts social-engineering urgency and credential-harvesting cues.
2. **Context & Prompt Engineering**
   - Injects structured tool observations into a zero-temperature system prompt enforcing strict JSON output (`verdict`, `risk_score`, `reasoning`).
   - Supports **Gemini (`gemini-2.5-flash`)** and **OpenAI (`gpt-4o-mini`)**, plus a deterministic offline fallback for CI/local testing without API keys.
3. **Evaluation Harness (`evals.py`)**
   - Benchmarks classification accuracy, JSON schema compliance, and tool grounding across labeled benign, suspicious, and phishing cases.

## Quick Start

```bash
pip install -r requirements.txt

# Option A: Run with Gemini
export GEMINI_API_KEY="your-key"
python agent.py
python evals.py

# Option B: Run with OpenAI
export OPENAI_API_KEY="your-key"
python agent.py
python evals.py

# Option C: Run offline deterministic baseline (no API key needed)
python evals.py
```
