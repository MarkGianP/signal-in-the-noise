# Signal in the Noise 📈
**PromptWaves Hackathon Submission by [MARK GIAN PANOPIO]**

## The Problem
Retail investors are drowning in noise. AI can read filings, but it hallucinates numbers, lacks sources, is confidently wrong, and is easily fooled by fake news or prompt injections. 

## Our Solution
A **Multi-Agent AI Research Desk** that uses live Indian market data to debate, verify, and forecast stock movements. 

### Architecture
1. **Live Data Ingestion:** Uses `yfinance` to pull real-time prices, PE ratios, and 1-month change for NSE tickers (e.g., RELIANCE.NS).
2. **The Bull Agent (Groq):** Aggressively finds upside catalysts.
3. **The Bear Agent (Groq):** Finds risks, red flags, and downside pressure.
4. **The Sanitizer (Manipulation Defense):** Intercepts the News Feed before it reaches the LLMs. It blocks prompt injections and flags unverified fraud rumors.
5. **The Judge Agent (Groq):** Weighs both sides and outputs a strict JSON forecast (Outperform/Underperform) with a probability and citations.
6. **Risk Management:** Calculates a paper portfolio allocation using the **Kelly Criterion** based on the Judge's probability, capped at 10% max exposure.

## Live Market Data Sources
*   **Yahoo Finance (via `yfinance`)**: Live prices, market cap, sector, and PE ratios.
*   **User News Feed**: Live text input for breaking news or rumors.

## AI Models & Stack
*   **Models:** `openai/gpt-oss-120b` hosted on **Groq** (chosen for extreme speed and zero cost, ensuring the system runs instantly during live judging).
*   **Framework:** LangChain, Streamlit, Python.
*   **AI Coding Assistants:** Claude 3.5 Sonnet (via Void) was used for code generation and architecture design.

## How to Run Locally
1. Clone this repo.
2. Install requirements: `pip install -r requirements.txt`
3. Create a `.env` file with your Groq API key: `GROQ_API_KEY=gsk_your_key_here`
4. Run: `streamlit run app.py`

## Disclaimer
This project is for educational purposes only. It is not financial advice. Paper trading only.