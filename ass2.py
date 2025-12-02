from groq import Groq
client=Groq(api_key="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")
style="short instructions","abbreviations","compactexamples"
system_prompt=f"you are a prompt generator,you need the generate the prompt structure{style}"
response=client.chat.completions.create(
    model="llama-3.3-70b-versatile",
      messages=[{"role": "system","content": system_prompt,},{"role": "user","content":"i have a exam in algebra and i need to what to study and how to study i need a time table for this and important topics formula and i want to take full mark in the exam :by this prompt generate me a correct grammer prompt"}],
    temperature=0.7,
    max_completion_tokens=8192,
    top_p=1
)
print(response.choices[0].message.content)