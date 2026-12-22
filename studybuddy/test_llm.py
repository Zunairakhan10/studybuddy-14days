from studybuddy.llm import get_llm

question = "Explain what an LLM is."

prompts = [
    "You are a patient teacher explaining concepts to beginners.",
    "You are a strict examiner. Give a precise and concise explanation.",
    "You are a friendly teacher who explains everything using cricket examples."
]

for prompt in prompts:
    print("\nSYSTEM:", prompt)

    llm = get_llm(temperature=0.3)

    reply = llm.invoke([
        ("system", prompt),
        ("human", question)
    ])

    print("AI:", reply.content)


print("\n--- TEMPERATURE EXPERIMENT ---")

for temp in [0, 1]:
    print(f"\nTemperature: {temp}")

    llm = get_llm(temperature=temp)

    reply = llm.invoke([
        ("system", "You are a creative but accurate teacher."),
        ("human", question)
    ])

    print(reply.content)