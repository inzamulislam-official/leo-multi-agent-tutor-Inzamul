from crewai import Task

class TutorTasks:
    def coordinate_task(self, agent, student_topic):
        return Task(
            description=f"Analyze the student's request for learning the topic: '{student_topic}'. Plan the session structure and pass it to the Explainer.",
            expected_output="A structured learning plan outline for the given topic.",
            agent=agent
        )

    def explanation_task(self, agent, student_topic):
        return Task(
            description=f"Take the learning plan for '{student_topic}' and provide a clear, detailed, and easy-to-understand explanation of the concept.",
            expected_output="A comprehensive explanation of the topic with examples.",
            agent=agent
        )

    def quiz_task(self, agent):
        return Task(
            description="Based on the explanation provided, create 3 practice quiz questions to test the student's understanding.",
            expected_output="3 well-structured quiz questions with options or prompts.",
            agent=agent
        )

    def evaluation_task(self, agent, student_answer):
        return Task(
            description=f"Evaluate the student's response: '{student_answer}'. Provide detailed feedback, corrections, and encouragement.",
            expected_output="Constructive evaluation report and feedback for the student.",
            agent=agent
        )
    