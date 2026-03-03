
def get_tasks():
    tasks=[]
    n=int(input("how many programming tasks do you want to schedule for today"))
    for i in range(n):
        print(f"Task {i+1}")
        name=input("enter the name of the task:")
        priority=input("priority(High/medium/low):").lower().strip()
        difficulty=input("difficulty (easy/medium/high) ").lower().strip()
    tasks.append({
            "name" :name,
            "priority" : priority,
            "difficulty":difficulty,
            "completed":False
        })
    print("DEBUG FINAL TASK LIST:",tasks)
    return tasks
def sort_by_priority(tasks):
    priority_order={"high":1,"medium":2,"low":3}
    tasks.sort(key=lambda x:priority_order.get(x["priority"],4))
def start_phase(phase_name,duration):
    print(f"\n-----{phase_name} phase started-----")
    print(f"Allocated time: {duration} minutes")
    input("press enter when you finished this phase...")
    print(f"{phase_name} phase completed")
def complete_tasks(tasks):
    for i,task in enumerate(tasks):
        print(f"task {i+1}")
        print(f"\n working on : {task['name']}")
        done=input("did you complete your task(yes/no):").lower()
        if done=="yes":
            task["completed"] = True
def analyze_performance(tasks):
    total=len(tasks)
    completed = sum(1 for task in tasks if task["completed"])
    hard_tasks = sum(1 for task in tasks if task["difficulty"]=="hard" )
    hard_completed= sum(1 for task in tasks if task["difficulty"] == "hard" and task["completed"])
    print("="*50)
    print(" PERFORMANCE SUMMARY ")
    print("="*50)
    print(f"total_tasks:{total}")
    print(f"Completed tasks:{completed}")
    print(f"completion rate : {(completed/total)*100:.2f}%")
    if hard_tasks>0:
        print(f"hard tasks success rate:{(hard_completed/hard_tasks)*100:.2f}%")
        print("="*50)
        print("SMART INSIGHTS")
        print("="*50)
        if completed==total:
            print("Excellent consistency! you completed all planned tasks")
        elif completed >= total/2:
            print("Good progress , but there is room for improvement")
        else:
            print("Focus needs improvement . try reducing task load next time")
    if hard_tasks>0 and hard_completed<hard_tasks:
        print("you struggled with hard problems. spend more time in understanding phase")
    else:
        print("good handling of difficult problems")
    print("session completed successfully")
def main():
    print("="*50)
    print("CODE FLOW")
    print("="*50)
    total_time=int(input("enter total session time (in minutes):"))
    phase1_time=int(total_time*0.3)
    phase2_time=int(total_time*0.3)
    phase3_time=int(total_time-(phase1_time+phase2_time))
    print("Session structure:")
    print(f"Understanding level: {phase1_time} minutes")
    print(f"Logic building Phase: {phase2_time} minutes")
    print(f"implementation phase: {phase3_time} minutes")
    tasks = get_tasks()
    sort_by_priority(tasks)
    print(" Taks sorted by priority:")
    for task in tasks:
        print(f"{task ['name']} - {task ['priority']} priority")
    start_phase("undertsanding",phase1_time)
    start_phase("logic building",phase2_time)
    start_phase("implementaion",phase3_time)
    complete_tasks(tasks)
    analyze_performance(tasks)
if __name__=="__main__":
    main()
