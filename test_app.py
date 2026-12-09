import pytest
from unittest.mock import patch, MagicMock
from app import sanitize_text, Forecast, fetch_live_data, run_agents

# ... your existing tests ...

def test_fetch_live_data_success():
    """Test that fetch_live_data returns a formatted string."""
    with patch('yfinance.Ticker') as mock_ticker:
        mock_instance = MagicMock()
        mock_instance.info = {
            'currentPrice': 100.0,
            'trailingPE': 20.0,
            'marketCap': 1000000,
            'sector': 'Technology'
        }
        mock_instance.history.return_value = MagicMock()
        mock_instance.history.return_value.__len__.return_value = 1
        mock_instance.history.return_value.__getitem__.return_value.iloc = [90.0, 100.0]
        mock_ticker.return_value = mock_instance
        
        result = fetch_live_data("TEST.NS")
        assert "TEST.NS" in result
        assert "100.0" in result

def test_fetch_live_data_error():
    """Test that fetch_live_data handles errors gracefully."""
    with patch('yfinance.Ticker', side_effect=Exception("API Error")):
        result = fetch_live_data("TEST.NS")
        assert "Error fetching data" in result

def test_kelly_criterion_calculation():
    """Test the Kelly Criterion logic (you should extract this to a function)."""
    # This is currently inline in your UI. You should extract it to a function
    # and test it here. For example:
    # def calculate_kelly(prob):
    #     return max(0, (2 * prob) - 1)
    # 
    # assert calculate_kelly(0.6) == 0.2
    # assert calculate_kelly(0.4) == 0.0
    # assert calculate_kelly(1.0) == 1.0
    pass

def test_json_parsing():
    """Test the JSON cleaning logic."""
    raw_json = '```json\n{"ticker": "TEST.NS", "direction": "OUTPERFORM"}\n```'
    clean_json = raw_json.replace("```json", "").replace("```", "").strip()
    assert clean_json == '{"ticker": "TEST.NS", "direction": "OUTPERFORM"}'
