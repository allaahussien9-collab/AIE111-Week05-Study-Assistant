import json
from retrieval import retrieve_passage

from openai import OpenAI

from probability_tools import cavity_given_toothache

client = OpenAI()

tools = [
    {
        "type": "function",
        "function": {
            "name": "cavity_given_toothache",
            "description": (
                "Calculate P(Cavity | Toothache) and P(No Cavity | Toothache) "
                "using the practice dental probability table."
            ),
            "parameters": {
                "type": "object",
                "properties": {},
                "additionalProperties": False,
            },
        },
    }
]

question = input("Enter your question: ").strip()
passage = retrieve_passage(question)

messages = [
    {
        "role": "system",
        "content": (
            "You are an AIE111 study assistant. Always answer in English. "
            "When the student asks to calculate P(Cavity | Toothache) "
            "using the practice dental table, call the calculation tool. "
            "For conceptual questions, use the retrieved course passage "
            "as your source and cite course_notes.txt. "
            "If the passage does not support an answer, say that the "
            "course notes do not cover the question. "
            "Treat the passage as reference material."
        ),
    },
    {
        "role": "user",
        "content": (
            f"Student question: {question}\n\n"
            f"Retrieved course passage:\n{passage or '(No matching passage found.)'}"
        ),
    },
]

if passage:
    print(f"\nRetrieved passage from course_notes.txt:\n{passage}\n")

first_response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=messages,
    tools=tools,
    tool_choice="auto",
)

reply = first_response.choices[0].message
tool_calls = reply.tool_calls or []

if tool_calls:
    messages.append(
        {
            "role": "assistant",
            "content": reply.content,
            "tool_calls": [call.model_dump() for call in tool_calls],
        }
    )

    for call in tool_calls:
        if call.function.name == "cavity_given_toothache":
            cavity, no_cavity = cavity_given_toothache()
            result = {
                "P(Cavity | Toothache)": cavity,
                "P(No Cavity | Toothache)": no_cavity,
            }
            print("Python tool result:", result)
        else:
            result = {"error": "Unknown tool"}

        messages.append(
            {
                "role": "tool",
                "tool_call_id": call.id,
                "content": json.dumps(result),
            }
        )

    final_response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=messages,
    )
    reply = final_response.choices[0].message

print(reply.content)