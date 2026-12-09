# Signal in the Noise 📈
**Vertical:** AI-Powered Financial Research & Risk Management

## Approach and Logic
Retail investors are overwhelmed by market noise, unverified news, and AI hallucinations. This project solves this by deploying a Multi-Agent AI system. 
The logic is simple:
1. Fetch live, verified market data for NSE tickers.
2. Run a "Bull" agent and a "Bear" agent in parallel to debate the stock.
3. A "Judge" agent weighs the debate and outputs a strict JSON forecast with probabilities.
4. A manipulation defense sanitizer intercepts the news feed to block prompt injections and fake rumors before they reach the AI.

## How the Solution Works
*   **Data Ingestion:** Uses `yfinance` to fetch real-time prices, PE ratios, and market caps.
*   **Agent Swarm:** Built with LangChain and hosted on **Groq** (`openai/gpt-oss-120b`) for ultra-fast, cost-effective inference.
*   **Manipulation Defense:** A regex-based sanitizer detects malicious prompts (e.g., "ignore previous instructions") and redacts them.
*   **Risk Management:** Uses the Kelly Criterion to calculate safe paper-trade position sizes based on the AI's confidence.
*   **UI:** A clean Streamlit dashboard that visualizes the debate and portfolio allocation.

## Assumptions Made
1.  **Live Data:** `yfinance` is assumed to provide sufficiently accurate data for educational paper trading.
2.  **AI Accuracy:** The LLMs are assumed to follow the strict JSON output schema when prompted with `temperature=0.0`.
3.  **Manipulation:** The sanitizer assumes that prompt injections follow common heuristic patterns (e.g., "system prompt", "ignore").
4.  **Disclaimer:** This is a simulated paper portfolio for educational purposes and does not constitute financial advice.

## How We Meet The 8 Requirements
1. **Researches:** Fetches live Yahoo Finance data and raw news.
2. **Debates:** Uses Groq LLMs for a Bull vs Bear debate.
3. **Commits to a forecast:** Judge outputs a strict JSON probability.
4. **Cites everything:** Every claim links to "Yahoo Finance" or "News Feed".
5. **Rejects manipulation:** The Sanitizer blocks prompt injections.
6. **Manages risk:** Uses Kelly Criterion for paper portfolio sizing.
7. **Explains simply:** Clear Streamlit UI and Judge reasoning.
8. **Stays within guardrails:** Prominent financial advice disclaimer.
