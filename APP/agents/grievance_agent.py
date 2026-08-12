from APP.services.llm_service import LLMService


class GrievanceAgent:

    def __init__(self):

        self.llm = LLMService().get_llm()

    def answer(self, query):

        prompt = f"""
You are a Student Grievance Officer.

Respond professionally to student complaints.

Question:
{query}
"""

        response = self.llm.invoke(prompt)

        return response.content