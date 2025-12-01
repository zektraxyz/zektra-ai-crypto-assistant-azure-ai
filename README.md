# Zektra AI Crypto Assistant - Azure AI

**Version:** 0.1.0-beta  
**Status:** Beta - Development

An AI-powered crypto assistant built on Azure AI services, providing intelligent insights, analysis, and assistance for cryptocurrency and blockchain-related queries.

## Features

- 🤖 **Azure AI Integration**: Powered by Azure OpenAI and Azure AI Services
- 💰 **Crypto Market Analysis**: Real-time cryptocurrency data and insights
- 📊 **Blockchain Intelligence**: Deep analysis of blockchain transactions and trends
- 🔐 **Secure & Private**: Enterprise-grade security with Azure AI
- 🚀 **Production Ready**: Built for reliability and scale
- 🌐 **FastAPI REST API**: Ready-to-use REST API for easy integration

## Installation

```bash
pip install zektra-ai-crypto-assistant-azure-ai
```

Or install from source:

```bash
git clone https://github.com/zektraxyz/zektra-ai-crypto-assistant-azure-ai.git
cd zektra-ai-crypto-assistant-azure-ai
pip install -e .
```

## Quick Start

### Basic Usage

```python
from zektra_crypto_assistant import CryptoAssistant

# Initialize assistant
assistant = CryptoAssistant()

# Ask crypto-related questions
response = assistant.ask(
    question="What is the current trend of Bitcoin?",
    context="crypto_market"
)

print(response.answer)
```

### With Azure AI Configuration

```python
from zektra_crypto_assistant import CryptoAssistant, AzureAIConfig

# Create custom config
config = AzureAIConfig(
    azure_endpoint="https://your-resource.openai.azure.com/",
    api_key="your-api-key",
    api_version="2024-02-15-preview",
    deployment_name="gpt-4"
)

assistant = CryptoAssistant(config=config)

# Get crypto analysis
analysis = assistant.analyze_market(
    symbol="BTC",
    timeframe="24h"
)
```

## Supported Features

- ✅ **Crypto Market Analysis** - Real-time market insights
- ✅ **Blockchain Transaction Analysis** - Deep dive into blockchain data
- ✅ **Portfolio Recommendations** - AI-powered investment insights
- ✅ **Risk Assessment** - Evaluate crypto investment risks
- 🔄 **Trading Signals** - Coming soon
- 🔄 **DeFi Analysis** - Coming soon

## Configuration

Create a `.env` file or set environment variables:

```env
# Azure AI Configuration
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_KEY=your-api-key
AZURE_OPENAI_API_VERSION=2024-02-15-preview
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4

# Optional: Azure AI Search (for enhanced context)
AZURE_SEARCH_ENDPOINT=https://your-search-service.search.windows.net
AZURE_SEARCH_API_KEY=your-search-key
AZURE_SEARCH_INDEX_NAME=crypto-index

# Crypto Data APIs (optional)
COINMARKETCAP_API_KEY=your-coinmarketcap-key
COINGECKO_API_KEY=your-coingecko-key
```

## FastAPI REST API

The package includes a FastAPI application for easy API access:

### Start the API Server

```bash
# Using uvicorn directly
uvicorn zektra_crypto_assistant.api:app --host 0.0.0.0 --port 8000

# Or using Python
python -m zektra_crypto_assistant.api

# Or using the run script
python run_api.py
```

### API Endpoints

- `GET /` - Root endpoint with API information
- `GET /health` - Health check endpoint
- `POST /ask` - Ask a crypto-related question
- `POST /market/analyze` - Analyze cryptocurrency market
- `POST /portfolio/analyze` - Analyze a cryptocurrency portfolio
- `POST /explain` - Explain a crypto/blockchain concept
- `GET /models` - Get Azure AI model information

### API Documentation

Once the server is running, visit:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Example API Usage

```python
import requests

# Ask a question
response = requests.post(
    "http://localhost:8000/ask",
    json={
        "question": "What is Bitcoin?",
        "context": "education",
        "use_search": False
    }
)
print(response.json()["answer"])

# Analyze market
response = requests.post(
    "http://localhost:8000/market/analyze",
    json={
        "symbol": "BTC",
        "timeframe": "24h"
    }
)
print(response.json()["answer"])

# Analyze portfolio
response = requests.post(
    "http://localhost:8000/portfolio/analyze",
    json={
        "holdings": {"BTC": 0.5, "ETH": 2.0}
    }
)
print(response.json()["answer"])
```

## Examples

See the `examples/` directory for more usage examples:

- `basic_query.py` - Simple crypto questions
- `market_analysis.py` - Market trend analysis
- `portfolio_analysis.py` - Portfolio recommendations
- `solana_market.py` - Solana (SOL) market and ecosystem analysis
- `api_example.py` - FastAPI REST API usage examples

## Development

```bash
# Install development dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Run linter
ruff check .

# Format code
black .
```

## Roadmap

- [x] Azure AI integration
- [x] Basic crypto assistant functionality
- [ ] Real-time market data integration
- [ ] Advanced portfolio analysis
- [ ] Trading signal generation
- [ ] DeFi protocol analysis
- [ ] Multi-chain support

## License

MIT License

## Support

- Website: https://zektra.xyz
- GitHub Issues: https://github.com/zektraxyz/zektra-ai-crypto-assistant-azure-ai/issues
