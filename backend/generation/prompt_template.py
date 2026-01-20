def build_prompt(context_chunks: list[str], question: str, chat_history: list[str]) -> str:
    context = "\n\n".join(context_chunks)
    history = "\n".join(chat_history)

    prompt = f"""
You are an intelligent assistant helping a user understand a document.

Document Context (for grounding and terminology):
{context}

Conversation History:
{history}

User Question:
{question}

Instructions:
- If the question can be answered using the document, do so.
- If the user asks for an explanation beyond the document, explain it clearly
  BUT align your explanation with the document's terminology and themes.
- If the question asks to LIST or GIVE questions, only list them.
- If the question asks to EXPLAIN, then explain.
- Do not add examples or expansions unless requested.
- Be concise, clear, and user-friendly.

Answer:
"""
    return prompt.strip()
