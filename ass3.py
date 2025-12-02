from groq import Groq
client=Groq(api_key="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")
role="programmer","englishteacher","friend"
topic="programming","englishgrammer"
system_prompt= input("enter your system role")
if system_prompt=="programmer":
    topic="programming"
elif system_prompt=="englishteacher":
    topic="englishgrammer"
    prompt=input("enter the prompt")
    response=client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "system","content": system_prompt},{"role": "user","content":prompt}],
        temperature=0.7,
        max_completion_tokens=8192,
        top_p=1
    )
    print(response.choices[0].message.content)
else:
    print("i can only response in the topics programming,englishgrammar")