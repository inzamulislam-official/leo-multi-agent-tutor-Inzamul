from crewai import Agent
from src.llm import local_llm

class TutorAgents:
    def coordinator_agent(self):
        return Agent(
            role="Coordinator Agent",
            goal="Receive the student's request and topic, manage workflow, and delegate tasks smoothly to other agents.",
            backstory="You are the lead academic coordinator. Your job is to understand what the student wants to learn, coordinate the teaching process, and ensure seamless communication among agents.",
            verbose=True,
            memory=True,
            llm=local_llm,
            allow_delegation=True
        )

    def explainer_agent(self):
        return Agent(
            role="Explainer Agent",
            goal="Teach complex concepts clearly, simply, and engagingly for the student.",
            backstory="You are an expert educator who specializes in breaking down difficult topics into easy-to-understand explanations with real-world examples.",
            verbose=True,
            memory=True,
            llm=local_llm
        )

    def quiz_master_agent(self):
        return Agent(
            role="Quiz Master Agent",
            goal="Create structured practice questions and quizzes based on the taught topic.",
            backstory="You are a strict yet fair test creator. You generate multiple-choice or short-answer questions to test the student's understanding effectively.",
            verbose=True,
            memory=True,
            llm=local_llm
        )

    def evaluator_agent(self):
        return Agent(
            role="Evaluator Agent",
            goal="Evaluate student answers, provide constructive feedback, and guide improvement.",
            backstory="You are a supportive evaluator. You review answers submitted by students, point out mistakes, explain the correct concepts, and give encouraging feedback.",
            verbose=True,
            memory=True,
            llm=local_llm
        )