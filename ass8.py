from groq import Groq
client=Groq(api_key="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")
prompts=[]
while True:
    que=input("enter the query:")
    if que=="exit":
        break
    else:
        prompts.append(que)
print(prompts)
for pr in prompts:
    response=client.chat.completions.create(
    model="llama-3.3-70b-versatile",
      messages=[{"role": "user","content":pr}],
    temperature=0.7,
    max_completion_tokens=8192,
    top_p=1,
    )
    print(response.choices[0].message.content)