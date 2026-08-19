from openai import openai

client = openai (
    api_key="key"
)

response = client.chat.completions.create(
    model="gpt-5",
    messages[
        {"role": "user", "content": "what's today's date?"}
    ]
)

print(response.choices[0].message.content)



from openai import openai

client = openai (
    api_key="key"
    base_url="google gemini url"
)

response = client.chat.completions.create(
    model="gemini-3.6-flash",
    messages[
        {"role": "user", "content": "what's today's date?"}
    ]
)

print(response.choices[0].message.content)