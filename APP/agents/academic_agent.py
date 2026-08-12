from APP.services.llm_service import LLMService


class AcademicAgent:

    def __init__(self):

        self.llm = LLMService().get_llm()

    def answer(self, query):

        prompt = f"""
You are an Academic Assistant.

Answer only academic questions.

Question:
{query}
"""

        response = self.llm.invoke(prompt)

        return response.content