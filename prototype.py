import csv

SUBJECTS = ["Maths", "Physics", "Python"]


def load_marks(filename):
    students = {}
    try:
        with open(filename, newline="") as f:
            for row in csv.DictReader(f):
                marks = {}
                for subject in SUBJECTS:
                    value = float(row[subject])
                    if value < 0 or value > 100:
                        raise ValueError("Marks must be 0-100")
                    marks[subject] = value
                students[row["Name"]] = marks
    except FileNotFoundError:
        print("Error: file not found")
    except ValueError as err:
        print("Invalid data:", err)
    return students


def get_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 75:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= 40:
        return "C"
    return "F"


def rank_students(students):
    result = []
    for name, marks in students.items():
        avg = sum(marks.values()) / len(marks)
        result.append((name, round(avg, 2), get_grade(avg)))
    result.sort(key=lambda r: r[1], reverse=True)
    return result


def weakest_subject(students):
    averages = {}
    for subject in SUBJECTS:
        total = sum(m[subject] for m in students.values())
        averages[subject] = round(total / len(students), 2)
    return min(averages, key=averages.get), averages


data = load_marks("marks.csv")
if data:
    ranking = rank_students(data)
    print("Rank  Name     Average  Grade")
    for pos, (name, avg, grade) in enumerate(ranking, 1):
        print(f"{pos:<5} {name:<8} {avg:<8} {grade}")
    print("\nTopper  :", ranking[0][0])
    print("Lowest  :", ranking[-1][0])
    weak, avgs = weakest_subject(data)
    print("Class averages:", avgs)
    print("Weakest subject:", weak)
