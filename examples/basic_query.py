"""Basic example of using Zektra Crypto Assistant."""

from zektra_crypto_assistant import CryptoAssistant

# Initialize assistant (loads config from .env or environment variables)
assistant = CryptoAssistant()

# Ask a simple question
print("Asking: What is Bitcoin?")
response = assistant.ask("What is Bitcoin?")
print(f"\nAnswer: {response.answer}\n")

# Ask with context
print("Asking: What are the current trends in DeFi?")
response = assistant.ask("What are the current trends in DeFi?", context="defi")
print(f"\nAnswer: {response.answer}\n")

# Explain a concept
print("Explaining: Staking")
response = assistant.explain_concept("staking")
print(f"\nExplanation: {response.answer}\n")

