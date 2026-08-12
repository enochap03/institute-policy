from APP.services.llm_service import LLMService


class HRAgent:

    def __init__(self):

        self.llm = LLMService().get_llm()

    def answer(self, query):

        prompt = f"""
You are an HR/Admin assistant.

Answer only HR-related questions politely.

Question:
{query}
"""

        response = self.llm.invoke(prompt)

        return response.content