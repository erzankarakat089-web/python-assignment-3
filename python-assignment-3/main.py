import os
import csv
import json

# ------------------------------
# Class 1: FileManager
# ------------------------------
class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        if os.path.exists(self.filename):
            print("Checking file... File found:", self.filename)
            return True
        else:
            print("Checking file... Error: students.csv not found. Please download the file from LMS.")
            return False

    def create_output_folder(self, folder='output'):
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"Checking output folder... Output folder created: {folder}/")
        else:
            print(f"Checking output folder... Output folder already exists: {folder}/")

# ------------------------------
# Class 2: DataLoader
# ------------------------------
class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                self.students = list(reader)
            print(f"Loading data... Data loaded successfully: {len(self.students)} students")
            return self.students
        except FileNotFoundError:
            print(f"Loading data... Error: File '{self.filename}' not found. Please check the filename.")
            return []
        except Exception as e:
            print(f"Loading data... Unexpected error: {e}")
            return []

    def preview(self, n=5):
        print("First 5 rows:")
        for i, row in enumerate(self.students[:n]):
            print(f"{row['student_id']} | {row['age']} | {row['gender']} | {row['country']} | GPA: {row['GPA']}")

# ------------------------------
# Class 3: DataAnalyser (Variant C – Sleep vs GPA)
# ------------------------------
class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        low_sleep_gpas = []
        high_sleep_gpas = []
        for row in self.students:
            try:
                sleep = float(row['sleep_hours'])
                gpa = float(row['GPA'])
                if sleep < 6:
                    low_sleep_gpas.append(gpa)
                else:
                    high_sleep_gpas.append(gpa)
            except ValueError:
                print(f"Warning: could not convert value for student {row.get('student_id', 'unknown')} — skipping row.")
                continue
        avg_low = round(sum(low_sleep_gpas) / len(low_sleep_gpas), 2) if low_sleep_gpas else 0
        avg_high = round(sum(high_sleep_gpas) / len(high_sleep_gpas), 2) if high_sleep_gpas else 0
        diff = round(avg_high - avg_low, 2)
        self.result = {
            "analysis": "Sleep vs GPA",
            "total_students": len(self.students),
            "low_sleep": {"students": len(low_sleep_gpas), "avg_gpa": avg_low},
            "high_sleep": {"students": len(high_sleep_gpas), "avg_gpa": avg_high},
            "gpa_difference": diff
        }
        return self.result

    def print_results(self):
        print("\nSleep vs GPA Analysis")
        print(f"Students sleeping < 6 hours : {self.result['low_sleep']['students']}")
        print(f"Average GPA (< 6 hours) : {self.result['low_sleep']['avg_gpa']}")
        print(f"Students sleeping >= 6 hours : {self.result['high_sleep']['students']}")
        print(f"Average GPA (>= 6 hours) : {self.result['high_sleep']['avg_gpa']}")
        print(f"Difference in avg GPA : {self.result['gpa_difference']}")
        print("\nANALYSIS RESULT")
        print(f"Analysis : {self.result['analysis']}")
        print(f"Total students : {self.result['total_students']}")
        print(f"Sleep < 6 hours: Students : {self.result['low_sleep']['students']} | Average GPA : {self.result['low_sleep']['avg_gpa']}")
        print(f"Sleep >= 6 hours: Students : {self.result['high_sleep']['students']} | Average GPA : {self.result['high_sleep']['avg_gpa']}")
        print(f"GPA difference : {self.result['gpa_difference']}")

# ------------------------------
# Class 4: ResultSaver
# ------------------------------
class ResultSaver:
    def __init__(self, result, output_path):
        self.result = result
        self.output_path = output_path

    def save_json(self):
        try:
            with open(self.output_path, 'w', encoding='utf-8') as f:
                json.dump(self.result, f, indent=4)
            print(f"Result saved to {self.output_path}")
        except Exception as e:
            print(f"Error saving JSON: {e}")

# ------------------------------
# Main program
# ------------------------------
def main():
    fm = FileManager('students.csv')
    if not fm.check_file():
        print("Stopping program.")
        return
    fm.create_output_folder()

    dl = DataLoader('students.csv')
    students = dl.load()
    if not students:
        return
    dl.preview()

    analyser = DataAnalyser(students)
    analyser.analyse()
    analyser.print_results()

    saver = ResultSaver(analyser.result, 'output/result.json')
    saver.save_json()

    print("\nLambda / Map / Filter")
    low_sleep = list(filter(lambda s: float(s['sleep_hours']) < 6, students))
    print(f"sleep_hours < 6 : {len(low_sleep)}")
    gpa_values = list(map(lambda s: float(s['GPA']), students))
    print(f"GPA values (first 5) : {gpa_values[:5]}")
    stressed = list(filter(lambda s: float(s['mental_stress_level']) > 7, students))
    print(f"mental_stress_level > 7 : {len(stressed)}")

    print("\nTesting exception handling with wrong file name...")
    test_loader = DataLoader("wrong_file.csv")
    test_loader.load()

if __name__ == "__main__":
    main()