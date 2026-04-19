import os
from openai import AzureOpenAI
from agent import get_actions
import requests
from dotenv import load_dotenv

load_dotenv()


client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
)
def send_to_llm(i):
    return client.chat.completions.create(
    messages= history,
    max_tokens=16384,
    temperature=1.0,
    top_p=1.0,
    model="gpt-5-chat"
)

actions  = get_actions()

json_example = '''          [
                {
                    "name": "string",
                    "param": [
                    0,
                    "string",
                    [
                        "string"
                    ]
                    ]
                }
            ]'''

history = [
        {
            "role": "system",
            "content": f'''You are a helpful assistant that draw with tiny pixel on pink background.
            You have all of this function to use is {actions}, return a json with actions to do the task
            the json need to be formatted like this {json_example}''',
        },
        
    ]

user_input = input("bonjour comment puis-je vous servir aujoud'hui ? \n")
while True:
    history.append({
        "role": "user",
        "content": user_input
    })
    response = send_to_llm(user_input)

    url = 'http://localhost:8000/agent'

    print("Je suis un gros débil", response.choices[0].message.content)

    x = requests.post(url, json = response.choices[0].message.content, headers={'Content-Type': 'application/json'})

    print("x", x)

    user_input = input(response.choices[0].message.content + '\n')

