# 🎓 Leo: Multi-Agent AI Tutor

Leo is a collaborative multi-agent study assistant built using **CrewAI** and **Ollama (Local LLM)**. Instead of a single monolithic bot, Leo uses specialized AI agents that work together to plan, teach, quiz, and evaluate students.

---

## 🤖 Agents and Their Roles

1. **Coordinator Agent:** Takes the student's request, manages the overarching workflow, and delegates tasks smoothly to other specialized agents.
2. **Explainer Agent:** Breaks down complex concepts into clear, easy-to-understand explanations with real-world examples.
3. **Quiz Master Agent:** Generates structured practice questions and quizzes based on the taught material.
4. **Evaluator Agent:** Reviews student responses, provides constructive feedback, corrections, and encouragement.

---

## 🏗️ Architecture & Interaction Flow

The system follows a sequential orchestration pattern where agents pass work to each other in real-time handoffs:

```text
Student Input ➔ Coordinator ➔ Explainer ➔ Quiz Master ➔ Evaluator ➔ Final Feedback