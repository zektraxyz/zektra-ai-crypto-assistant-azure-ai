"""Configuration management for Zektra Crypto Assistant."""

from typing import Optional
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class AzureAIConfig(BaseSettings):
    """Configuration for Azure AI services."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # Azure OpenAI Configuration
    azure_openai_endpoint: str = Field(
        ...,
        description="Azure OpenAI endpoint URL",
        alias="AZURE_OPENAI_ENDPOINT",
    )
    azure_openai_api_key: str = Field(
        ...,
        description="Azure OpenAI API key",
        alias="AZURE_OPENAI_API_KEY",
    )
    azure_openai_api_version: str = Field(
        default="2024-02-15-preview",
        description="Azure OpenAI API version",
        alias="AZURE_OPENAI_API_VERSION",
    )
    azure_openai_deployment_name: str = Field(
        default="gpt-4",
        description="Azure OpenAI deployment name",
        alias="AZURE_OPENAI_DEPLOYMENT_NAME",
    )

    # Azure AI Search Configuration (Optional)
    azure_search_endpoint: Optional[str] = Field(
        default=None,
        description="Azure AI Search endpoint URL",
        alias="AZURE_SEARCH_ENDPOINT",
    )
    azure_search_api_key: Optional[str] = Field(
        default=None,
        description="Azure AI Search API key",
        alias="AZURE_SEARCH_API_KEY",
    )
    azure_search_index_name: Optional[str] = Field(
        default=None,
        description="Azure AI Search index name",
        alias="AZURE_SEARCH_INDEX_NAME",
    )

    # Model Configuration
    default_model: str = Field(
        default="gpt-4",
        description="Default model to use",
        alias="DEFAULT_MODEL",
    )
    max_tokens: int = Field(
        default=2000,
        description="Maximum tokens for responses",
        alias="MAX_TOKENS",
    )
    temperature: float = Field(
        default=0.7,
        description="Temperature for model responses",
        alias="TEMPERATURE",
    )

    # Crypto Data APIs (Optional)
    coinmarketcap_api_key: Optional[str] = Field(
        default=None,
        description="CoinMarketCap API key",
        alias="COINMARKETCAP_API_KEY",
    )
    coingecko_api_key: Optional[str] = Field(
        default=None,
        description="CoinGecko API key",
        alias="COINGECKO_API_KEY",
    )

    @property
    def azure_endpoint(self) -> str:
        """Get Azure OpenAI endpoint."""
        return self.azure_openai_endpoint

    @property
    def api_key(self) -> str:
        """Get Azure OpenAI API key."""
        return self.azure_openai_api_key

    @property
    def api_version(self) -> str:
        """Get Azure OpenAI API version."""
        return self.azure_openai_api_version

    @property
    def deployment_name(self) -> str:
        """Get Azure OpenAI deployment name."""
        return self.azure_openai_deployment_name

