from APP.services.llm_service import LLMService


class RouterAgent:

    def __init__(self):

        self.llm = LLMService().get_llm()

    def route(self, query):

        prompt = f"""
You are a routing agent.

Classify the following user query into ONLY ONE category.

Categories:

1. HR
2. Academic
3. Grievance

Return ONLY the category name.

Query:
{query}
"""

        response = self.llm.invoke(prompt)

        return response.content.strip()