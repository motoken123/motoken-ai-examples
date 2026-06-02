"""
MoToken AI - Streaming Example
Watch the response arrive token by token
"""

import openai

client = openai.OpenAI(
    api_key="sk-your-motoken-key",
    base_url="https://api.motoken.top/v1"
)

# Stream the response
stream = client.chat.completions.create(
    model="deepseek-v3.2",
    messages=[
        {"role": "user", "content": "Explain quantum computing in simple terms"}
    ],
    stream=True  # Enable streaming
)

print("Streaming response:\n")
for chunk in stream:
    if chunk.choices[0].delta.content is not None:
        print(chunk.choices[0].delta.content, end="", flush=True)

print("\n\nDone!")
