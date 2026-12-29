# MistralTest

Minimal Mistral chat completion example using the official Python SDK.

## Setup

1. Install the official SDK:

   ```bash
   pip install mistralai
   ```

2. Generate an API key: sign in to [Mistral Studio](https://console.mistral.ai), open the **API keys** section, and create a new key.

3. Set the key as an environment variable in your terminal:

   ```bash
   # macOS / Linux
   export MISTRAL_API_KEY="your-api-key"

   # Windows PowerShell
   $env:MISTRAL_API_KEY="your-api-key"
   ```

## Run

From the project folder:

```bash
python main.py
```
