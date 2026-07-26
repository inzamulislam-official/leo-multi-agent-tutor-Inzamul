from src.crew import LeoTutorCrew

if __name__ == "__main__":
    print("## Welcome to Leo: Multi-Agent AI Tutor ##")
    print("------------------------------------------")
    
    topic_input = input("Enter a topic you want to learn: ")
    
    print(f"\n[INFO] Leo's agents are starting to collaborate on: {topic_input}...\n")

    tutor_crew = LeoTutorCrew(topic=topic_input, student_answer="I think it is a great tool for automation.")
    result = tutor_crew.run()
    
    print("\n\n########################")
    print("## Final Tutor Output ##")
    print("########################\n")
    print(result)