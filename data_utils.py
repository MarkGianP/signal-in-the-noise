import yfinance as yf
import streamlit as st
from typing import Any

@st.cache_data(ttl=300) 
def fetch_live_data(ticker: str) -> str:
    """
    Fetches live market data from Yahoo Finance.
    
    Args:
        ticker (str): The NSE ticker symbol (e.g., RELIANCE.NS).
        
    Returns:
        str: Formatted string of market data.
    """
    try:
        stock: Any = yf.Ticker(ticker)
        info: dict = stock.info
        hist: Any = stock.history(period="1mo")
        
        price_change: float = 0.0
        if len(hist) > 0:
            price_change = ((hist['Close'].iloc[-1] - hist['Close'].iloc[0]) / hist['Close'].iloc[0]) * 100

        return f"""
        Ticker: {ticker}
        Current Price: {info.get('currentPrice', 'N/A')}
        1-Month Price Change: {price_change:.2f}%
        PE Ratio: {info.get('trailingPE', 'N/A')}
        Market Cap: {info.get('marketCap', 'N/A')}
        Sector: {info.get('sector', 'N/A')}
        """
    except Exception as e:
        return f"Error fetching data for {ticker}: {e}"
