#!/bin/bash
# MoToken AI - cURL Examples
# Replace sk-your-motoken-key with your actual API key from global.motoken.top

API_KEY="sk-your-motoken-key"
BASE_URL="https://api.motoken.top/v1"

# 1. Basic chat completion
echo "=== Basic Chat ==="
curl -s "$BASE_URL/chat/completions" \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek-v3.2",
    "messages": [{"role": "user", "content": "Say hello in 5 languages"}]
  }' | python3 -m json.tool

# 2. Streaming response
echo -e "\n=== Streaming ==="
curl -s "$BASE_URL/chat/completions" \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek-v3.2",
    "messages": [{"role": "user", "content": "Count from 1 to 5"}],
    "stream": true
  }'

# 3. List available models
echo -e "\n\n=== Available Models ==="
curl -s "$BASE_URL/models" \
  -H "Authorization: Bearer $API_KEY" | python3 -c "
import sys, json
data = json.load(sys.stdin)
models = [m['id'] for m in data.get('data', [])]
print(f'Total models: {len(models)}')
for m in sorted(models)[:15]:
    print(f'  - {m}')
print(f'  ... and {len(models)-15} more')
"

# 4. Using DeepSeek R1 (reasoning model)
echo -e "\n=== DeepSeek R1 (Reasoning) ==="
curl -s "$BASE_URL/chat/completions" \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek-r1",
    "messages": [{"role": "user", "content": "What is 15! + sqrt(144)?"}]
  }' | python3 -c "
import sys, json
data = json.load(sys.stdin)
print(data['choices'][0]['message']['content'][:500])
"
