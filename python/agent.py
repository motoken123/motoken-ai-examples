"""
MoToken AI - Agent with Tool Calling
Build an AI agent that can call functions
"""

import openai
import json

client = openai.OpenAI(
    api_key="sk-your-motoken-key",
    base_url="https://api.motoken.top/v1"
)

# Define tools the agent can use
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get current weather for a city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "City name"}
                },
                "required": ["city"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calculate",
            "description": "Evaluate a math expression",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {"type": "string", "description": "Math expression to evaluate"}
                },
                "required": ["expression"]
            }
        }
    }
]

# Simulated tool implementations
def get_weather(city):
    """Simulated weather API"""
    return json.dumps({"city": city, "temp": "22°C", "condition": "sunny"})

def calculate(expression):
    """Safely evaluate math"""
    try:
        result = eval(expression, {"__builtins__": {}}, {})
        return json.dumps({"expression": expression, "result": result})
    except:
        return json.dumps({"error": "Invalid expression"})

# Agent loop
messages = [{"role": "user", "content": "What's the weather in Tokyo? Also, what is 15 * 23?"}]

response = client.chat.completions.create(
    model="deepseek-v3.2",
    messages=messages,
    tools=tools,
    tool_choice="auto"
)

# Process tool calls
msg = response.choices[0].message
messages.append(msg)

if msg.tool_calls:
    for tool_call in msg.tool_calls:
        fn_name = tool_call.function.name
        fn_args = json.loads(tool_call.function.arguments)
        
        print(f"🔧 Agent calls: {fn_name}({fn_args})")
        
        # Execute the function
        if fn_name == "get_weather":
            result = get_weather(**fn_args)
        elif fn_name == "calculate":
            result = calculate(**fn_args)
        else:
            result = json.dumps({"error": "Unknown function"})
        
        print(f"📤 Result: {result}")
        
        # Add tool result to messages
        messages.append({
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": result
        })
    
    # Get final response
    final = client.chat.completions.create(
        model="deepseek-v3.2",
        messages=messages
    )
    print(f"\n🤖 Agent: {final.choices[0].message.content}")
