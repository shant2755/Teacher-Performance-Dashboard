import pandas as pd
import numpy as np

def generate_teacher_data():
    subjects = ["Mathematics", "Physics", "Chemistry", "English", "Hindi", "Social Science"]
    sections = ["Primary", "Middle", "Secondary"]
    names = ["Aarav", "Priya", "Vikram", "Saanvi", "Rohan", "Ananya", "Amit", "Meera", "Karan", "Ishita"]
    last_names = ["Sharma", "Verma", "Patil", "Deshmukh", "Joshi", "Mehta"]

    data = []
    for i in range(50):
        name = f"{np.random.choice(names)} {np.random.choice(last_names)}"
        status = np.random.choice(["Active", "Resigned"], p=[0.85, 0.15])
        late_count = np.random.randint(0, 20)
        
        # Unique Logic: Experience aur Performance ka correlation
        exp = np.random.randint(1, 25)
        int_score = min(100, 60 + (exp * 1.2) + np.random.randint(-10, 10))
        
        data.append({
            "TeacherID": f"TID-{1000+i}",
            "Name": name,
            "Subject": np.random.choice(subjects),
            "Section": np.random.choice(sections),
            "Status": status,
            "Internal_Score": round(int_score, 1),
            "External_Score": round(int_score - np.random.randint(2, 10), 1),
            "Late_Days": late_count,
            "Experience_Yrs": exp
        })
    
    df = pd.DataFrame(data)
    df.to_csv("teacher_performance_data.csv", index=False)
    print("✅ New Dataset created: teacher_performance_data.csv")

if __name__ == "__main__":
    generate_teacher_data()