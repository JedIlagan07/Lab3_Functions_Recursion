#grades.py

def compute_grade(score):
    return sum(score) / len(score)

def assign_grades(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"
    
def generate_remark(grade):
    remarks = {
        "A": "Excellent Performance!",
        "B": "Good Performance",
        "C": "Satisfactory Performance",
        "D": "Needs improvement",
        "F": "Failing status"
    }
    return remarks.get(grade, "Invalid grade.")


   