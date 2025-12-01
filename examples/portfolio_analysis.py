"""Example of portfolio analysis using Zektra Crypto Assistant."""

from zektra_crypto_assistant import CryptoAssistant

# Initialize assistant
assistant = CryptoAssistant()

# Define a sample portfolio
portfolio = {
    "BTC": 0.5,
    "ETH": 2.0,
    "SOL": 10.0,
}

print(f"Analyzing portfolio: {portfolio}")
response = assistant.analyze_portfolio(holdings=portfolio)
print(f"\nAnalysis:\n{response.answer}\n")

