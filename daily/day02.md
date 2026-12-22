# Day 02 — Set Up and Make Your First LLM Call

**Challenge:** 14 Days of AI Agents  
**Topic:** First LLM Call using LangChain and Groq

## 1. What I Learned

- Virtual environments isolate project dependencies.
- LangChain provides a common interface for interacting with language models.
- An API allows different applications to communicate.
- API keys authenticate requests and must remain private.
- System messages define the model's role and behaviour.
- Temperature controls randomness in model responses.

## 2. Environment Setup

Created a Python virtual environment using:

```bash
python -m venv .venv
```

Installed the required packages:

```bash
pip install langchain langchain-groq python-dotenv
```

## 3. First LLM Call

Connected to Groq using LangChain's ChatGroq integration.

Created `studybuddy/llm.py` with a reusable `get_llm()` function.

Successfully tested the model using a system message and a human message.

## 4. System Message Experiment

Tested the same question with three different system messages:

1. Patient teacher.
2. Strict examiner.
3. Friendly teacher using cricket examples.

**Observation:** [Add your actual observations.]

## 5. Temperature Experiment

Compared model responses at temperature 0 and temperature 1.

**Observation:** [Add your actual observations.]

## 6. Key Takeaway

Today I learned how to create a Python environment, securely configure an API key and connect an LLM using LangChain.

I also understood how system messages and temperature influence model responses.

**Next:** Day 3 — Open and Closed Models: Groq, Ollama and LangChain.