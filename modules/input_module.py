
import pandas as pd

def load_students(file_path):
    df = pd.read_excel(file_path)
    
    students = []
    for _, row in df.iterrows():
        students.append({
            'roll': int(row['Roll No']),
            'name': row['Name'],
            'branch': row['Branch']
        })
    
    return students
