import os
from openai import OpenAI


client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=os.environ["OPENROUTER_API_KEY"])

def llamaBLUE(bluetooth):
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": "You can only ouptut a ✅ if they pass the requirements also dont give explanation but if they fail output ❌ along with the explanation."
            },
            {
                "role": "user",
                "content": f"Requirent: Bluetooth should be OFF but {bluetooth}.",
            }
        ],
        temperature=0,
        model="nvidia/nemotron-3.5-lightning:free",
        stream=False,
    )

    return chat_completion.choices[0].message.content