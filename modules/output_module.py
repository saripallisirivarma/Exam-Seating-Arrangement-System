
import pandas as pd

def save_to_excel(seating, file_name):
    data = []

    for room, students in seating.items():
        for s in students:
            if s:
                data.append([room, s['roll'], s['name'], s['branch']])
            else:
                data.append([room, "-", "Empty", "-"])

    df = pd.DataFrame(data, columns=["Room", "Roll No", "Name", "Branch"])
    df.to_excel(file_name, index=False)
