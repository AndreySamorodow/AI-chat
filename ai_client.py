from g4f.client import Client


client = Client()

async def get_answer_ai(prompt:str):
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{
            "role":"user",
            "content":prompt
        }]
    )

    return response.choices[0].message.content