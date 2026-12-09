# Signal in the Noise 📈
**Vertical:** AI-Powered Financial Research & Risk Management

## 🏗️ Approach and Logic
Retail investors are overwhelmed by market noise. This project deploys a Multi-Agent AI system to fetch verified data, debate it, and output a risk-managed forecast.

## ⚙️ How the Solution Works
- **Data Ingestion:** `yfinance` fetches live NSE prices, PE ratios, and market caps.
- **Parallel Agent Swarm:** Built with LangChain and hosted on **Groq** (`openai/gpt-oss-120b`). Uses `ThreadPoolExecutor` to run Bull and Bear agents simultaneously for maximum efficiency.
- **Manipulation Defense:** A sanitizer detects malicious prompts (e.g., "ignore previous instructions") and redacts them before they reach the LLM.
- **Risk Management:** Uses the Kelly Criterion to calculate safe paper-trade position sizes.
- **UI:** Clean Streamlit dashboard with full accessibility tooltips.

## 🧠 Assumptions Made
1. `yfinance` provides sufficiently accurate data for educational paper trading.
2. LLMs follow strict JSON output when prompted with `temperature=0.0`.
3. Prompt injections follow common heuristic patterns.

## 🧪 Testing
Run `pytest tests/` to execute unit tests covering the manipulation defense sanitizer and the Pydantic JSON schema validation.

## 🛡️ Guardrails
This is a simulated paper portfolio for educational purposes. It does not constitute financial advice.
