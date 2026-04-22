import os
from anthropic import Anthropic
from dotenv import load_dotenv
from tools import calculator

load_dotenv()
client = Anthropic()

available_functions = {
    "calculator": calculator,
}

tools = [
    {
        "name": "calculator",
        "description": "Evaluates a mathematical expression and returns the result. Use for any arithmetic calculation: addition, subtraction, multiplication, division, exponentiation, parentheses. Example inputs: '15 * 23', '(2 + 3) * 5', '100 / 4'.",
        "input_schema": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "Mathematical expression to evaluate, e.g. '15 * 23' or '(2 + 3) ** 4'."
                }
            },
            "required": ["expression"]
        }
    }
]

messages = [
    {"role": "user", "content": "Kolik je 73819 krát 91247?"}
]

while True:
    response = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=1024,
        tools=tools,
        messages=messages,
    )

    print(f"\n[Stop reason: {response.stop_reason}]")

    messages.append({"role": "assistant", "content": response.content})

    if response.stop_reason == "end_turn":
        for block in response.content:
            if block.type == "text":
                print(f"\nFinální odpověď:\n{block.text}")
        break

    if response.stop_reason == "tool_use":
        tool_results = []

        for block in response.content:
            if block.type == "tool_use":
                tool_name = block.name
                tool_input = block.input
                tool_use_id = block.id

                print(f"[Claude volá nástroj: {tool_name}({tool_input})]")

                function_to_call = available_functions[tool_name]
                result = function_to_call(**tool_input)

                print(f"[Výsledek nástroje: {result}]")

                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": tool_use_id,
                    "content": result,
                })

        messages.append({"role": "user", "content": tool_results})