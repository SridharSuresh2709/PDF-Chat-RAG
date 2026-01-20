from backend.generation.prompt_template import build_prompt

class RAGPipeline:
    def __init__(self, retriever, llm):
        self.retriever = retriever
        self.llm = llm

    def answer(self, question: str, chat_history: list[str]):
        context_chunks = self.retriever.retrieve(question)
        prompt = build_prompt(context_chunks, question, chat_history)
        answer = self.llm.generate(prompt)
        return answer
