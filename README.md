# 🚀 MoToken AI - Quick Start Examples

Get started with Chinese AI models (DeepSeek, Qwen, GLM) in 30 seconds. **OpenAI-compatible API — just change the base URL.**

## 💰 Why MoToken?

| Model | Input Price | Output Price | vs GPT-4o |
|-------|------------|-------------|-----------|
| GPT-4o | $2.50/M | $10.00/M | baseline |
| **DeepSeek V3.2** | **$0.28/M** | **$1.10/M** | **10x cheaper** |
| **DeepSeek V4 Flash** | **$0.14/M** | **$0.42/M** | **17x cheaper** |
| **Qwen3 235B** | **$0.40/M** | **$1.20/M** | **8x cheaper** |

## ⚡ 30-Second Setup

1. **Get API Key**: Sign up at [global.motoken.top](https://global.motoken.top) — free $2 credits
2. **Change 2 lines of code** (see examples below)
3. **Done** — same OpenAI SDK, same response format

## 📂 Examples

| Language | File | Description |
|----------|------|-------------|
| Python | [python/chat.py](python/chat.py) | Basic chat completion |
| Python | [python/streaming.py](python/streaming.py) | Streaming responses |
| Python | [python/agent.py](python/agent.py) | AI Agent with tool calling |
| JavaScript | [javascript/chat.mjs](javascript/chat.mjs) | Node.js chat completion |
| cURL | [curl/examples.sh](curl/examples.sh) | Raw HTTP requests |
| Cursor | [cursor-setup/README.md](cursor-setup/README.md) | Setup guide for Cursor IDE |

## 🐍 Python Quick Start

```python
import openai

# Just change these 2 lines from your existing OpenAI code:
client = openai.OpenAI(
    api_key="sk-your-motoken-key",           # was: sk-your-openai-key
    base_url="https://api.motoken.top/v1"    # was: https://api.openai.com/v1
)

# Then use it exactly like OpenAI
response = client.chat.completions.create(
    model="deepseek-v3.2",
    messages=[{"role": "user", "content": "Write a Python REST API"}]
)
print(response.choices[0].message.content)
```

## 🟢 JavaScript Quick Start

```javascript
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: 'sk-your-motoken-key',
  baseURL: 'https://api.motoken.top/v1',
});

const response = await client.chat.completions.create({
  model: 'deepseek-v3.2',
  messages: [{ role: 'user', content: 'Hello!' }],
});
console.log(response.choices[0].message.content);
```

## 🖥️ Cursor IDE Setup

1. Open Cursor Settings → Models → OpenAI API Key
2. Enter your MoToken API key
3. Set Base URL to `https://api.motoken.top/v1`
4. Select model: `deepseek-v3.2` or `qwen3-235b-a22b-instruct-2507`
5. Start coding! 🎉

## 📋 Available Models

Popular models available through MoToken:

| Model | Best For | Price Tier |
|-------|----------|-----------|
| `deepseek-v4-flash` | Fast coding, cheap | 💚 Budget |
| `deepseek-v3.2` | Coding, general | 💛 Best value |
| `deepseek-r1` | Reasoning, math | 🧠 Thinking |
| `qwen3-235b-a22b-instruct-2507` | Multilingual, coding | 💛 Best value |
| `qwen3-coder-480b-a35b-instruct` | Large codebase | 🧠 Advanced |
| `glm-5` | General, Chinese tasks | 💛 Best value |
| `kimi-k2-instruct` | Long context | 🧠 Advanced |

Full model list: [pricing.motoken.top](https://pricing.motoken.top)

## 🔑 Get Your API Key

1. Visit [global.motoken.top/signup](https://global.motoken.top/signup.html)
2. Create account (email only, no KYC)
3. API key is generated automatically
4. Free $2 credits to start

## 🛡️ Trust & Safety

- **Zero data storage** — we're a routing layer, your data never touches our servers
- **OpenAI-compatible** — standard API, no vendor lock-in
- **Multiple payment** — credit card or USDT/SOL/BTC via crypto
- **No KYC required** — sign up with just an email

## 📄 License

MIT — use these examples however you want.

---

**[Get started free →](https://global.motoken.top)**
