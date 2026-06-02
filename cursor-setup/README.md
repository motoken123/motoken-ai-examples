# 🖥️ Using MoToken AI with Cursor IDE

## Setup Steps

1. Open **Cursor Settings** (Ctrl+, / Cmd+,)
2. Go to **Models** section
3. Find **OpenAI API Key** field
4. Enter your MoToken API key: `sk-your-motoken-key`
5. Set **Base URL** to: `https://api.motoken.top/v1`
6. In the model dropdown, type or select one of:
   - `deepseek-v3.2` (recommended for coding)
   - `deepseek-v4-flash` (fastest, cheapest)
   - `qwen3-coder-480b-a35b-instruct` (large codebase)
7. Start coding! 🎉

## Cost Comparison

Using Cursor with MoToken vs OpenAI:

| Scenario | OpenAI (GPT-4o) | MoToken (DeepSeek V3.2) |
|----------|-----------------|------------------------|
| 8h coding session | ~$3-5/day | ~$0.30-0.50/day |
| Monthly (20 days) | ~$60-100 | ~$6-10 |

## Tips

- For quick autocomplete: use `deepseek-v4-flash` ($0.14/M tokens)
- For complex refactoring: use `deepseek-v3.2` ($0.28/M tokens)
- For reasoning-heavy tasks: use `deepseek-r1` ($1.10/M tokens)
- MoToken is fully OpenAI-compatible — all Cursor features work out of the box

## Get Your API Key

Visit [global.motoken.top](https://global.motoken.top) → Sign up → API key is auto-generated.
