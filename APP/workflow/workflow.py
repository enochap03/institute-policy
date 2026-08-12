from APP.agents.router_agent import RouterAgent
from APP.agents.hr_agent import HRAgent
from APP.agents.academic_agent import AcademicAgent
from APP.agents.grievance_agent import GrievanceAgent


class Workflow:

    def __init__(self):

        self.router = RouterAgent()

        self.hr = HRAgent()

        self.academic = AcademicAgent()

        self.grievance = GrievanceAgent()

    def process_query(self, query):

        category = self.router.route(query)

        print("\nDetected Category:", category)

        category = category.lower()

        if "hr" in category:
            return self.hr.answer(query)

        elif "academic" in category:
            return self.academic.answer(query)

        elif "grievance" in category:
            return self.grievance.answer(query)

        else:
            return "Unable to classify the query."