"""
MoToken AI - Basic Chat Example
OpenAI-compatible API, just change base_url and api_key
"""

import openai

# Initialize client with MoToken
client = openai.OpenAI(
    api_key="sk-your-motoken-key",           # Get yours at global.motoken.top
    base_url="https://api.motoken.top/v1"    # OpenAI-compatible endpoint
)

# Send a chat completion request
response = client.chat.completions.create(
    model="deepseek-v3.2",
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Write a Python function that merges two sorted lists"}
    ],
    temperature=0.7,
    max_tokens=1000
)

print("Response:")
print(response.choices[0].message.content)
print(f"\nTokens used: {response.usage.total_tokens}")
print(f"Model: {response.model}")
