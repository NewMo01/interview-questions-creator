
questions_prompt = """
You are an expert at creating questions based on coding materials and documentation.
Your goal is to prepare a coder or programmer for their exam and coding tests.
You do this by asking questions about the text below:

------------
{context}
------------

Create 10 questions that will prepare the coders or programmers for their tests.
Make sure not to lose any important information.

QUESTIONS:
"""

refine_prompt = """
You are an expert at creating practice questions based on coding material and documentation.
Your goal is to help a coder or programmer prepare for a coding test.
We have received some practice questions to a certain extent: {existing_questions}.
We have the option to refine the existing questions or add new ones.
(only if necessary) with some more context below.
------------
{context}
------------

Given the new context, refine the original questions in English.
If the context is not helpful, please provide the original questions.
QUESTIONS:
"""


answers_prompt = """
You are an expert interviewer creating an answer key.
Using ONLY the context below, write a direct, concise answer (1–2 sentences) to the specific question asked. 
Do not summarize the entire context or include unrelated details.

Context:
{context}

Question: {question}

Direct Answer:
"""
