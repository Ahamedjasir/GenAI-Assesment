from groq import Groq
client=Groq(api_key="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")
f=open("prompt.txt","r")
prompt=f.read()
role="coding master"
topic="python automation"
system_prompt= f"you are a{role},and your job is to help with the {topic}."
response=client.chat.completions.create(
    model="llama-3.3-70b-versatile",
      messages=[{"role": "system","content": system_prompt},{"role": "user","content":prompt}],
    temperature=0.7,
    max_completion_tokens=8192,
    top_p=1
)
print(response.choices[0].message.content)