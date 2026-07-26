from crewai import Crew, Process
from src.agents.tutor_agents import TutorAgents
from src.tasks.tutor_tasks import TutorTasks

class LeoTutorCrew:
    def __init__(self, topic: str, student_answer: str = "No answer provided yet."):
        self.topic = topic
        self.student_answer = student_answer

    def run(self):
        agents_def = TutorAgents()
        tasks_def = TutorTasks()

        coordinator = agents_def.coordinator_agent()
        explainer = agents_def.explainer_agent()
        quiz_master = agents_def.quiz_master_agent()
        evaluator = agents_def.evaluator_agent()

        t1 = tasks_def.coordinate_task(coordinator, self.topic)
        t2 = tasks_def.explanation_task(explainer, self.topic)
        t3 = tasks_def.quiz_task(quiz_master)
        t4 = tasks_def.evaluation_task(evaluator, self.student_answer)

        leo_crew = Crew(
            agents=[coordinator, explainer, quiz_master, evaluator],
            tasks=[t1, t2, t3, t4],
            process=Process.sequential,
            memory=True,
            verbose=True
        )

        result = leo_crew.kickoff()
        return result