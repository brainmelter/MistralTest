import os

from mistralai import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

response = client.chat.complete(
    model="mistral-5-0-flash",
    messages=[
        {
            "role": "user",
            "content": "Explain quantum computing in one sentence.",
        }
    ],
)

print(response.choices[0].message.content)
