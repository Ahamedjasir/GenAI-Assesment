from groq import Groq
import json
client=Groq(api_key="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")
prompt="my name is ahamedjasir my age is 22 iam from thittuvilai,convert this into proper json format"
response=client.chat.completions.create(
    model="llama-3.3-70b-versatile",
      messages=[{"role": "user","content":prompt}],
    temperature=0.7,
    max_completion_tokens=8192,
    top_p=1,
    response_format={"type":"json_object"}
)
data=response.choices[0].message.content
dic=json.loads(data)
print(dic,type(dic))