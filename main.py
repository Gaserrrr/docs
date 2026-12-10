"""Minimal Mistral chat completion example using the official Python SDK.

Setup
-----
1. Install the SDK:

   pip install mistralai

2. Generate an API key in Mistral Studio (La Plateforme):

   - Sign in at https://console.mistral.ai
   - Go to API Keys: https://console.mistral.ai/api-keys
   - Click "Create new key", give it a name, and copy the value
     (it is shown only once)

3. Set the key in your terminal:

   export MISTRAL_API_KEY="your-key-here"

Run from this project folder:

   python main.py
"""

import os

from mistralai.client import Mistral


def main() -> None:
    api_key = os.environ["MISTRAL_API_KEY"]
    model = "mistral-small-latest"

    client = Mistral(api_key=api_key)

    chat_response = client.chat.complete(
        model=model,
        messages=[
            {"role": "user", "content": "What is the best French cheese?"},
        ],
    )

    print(chat_response.choices[0].message.content)


if __name__ == "__main__":
    main()
