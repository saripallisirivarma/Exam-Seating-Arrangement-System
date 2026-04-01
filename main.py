
from modules.input_module import load_students
from modules.processing_module import generate_room_seating
from modules.output_module import save_to_excel
from modules.utility_module import print_seating

def main():
    file_path = "/content/drive/MyDrive/SeatingSystem/data/input_students_100.xlsx"

    students = load_students(file_path)

    # user input
    rooms = input("Enter room numbers (comma separated): ").split(",")
    capacity = int(input("Enter capacity per room: "))

    seating = generate_room_seating(students, rooms, capacity)

    print_seating(seating)

    save_to_excel(seating, "/content/drive/MyDrive/SeatingSystem/seating.xlsx")

    print("//nExcel generated")  

if __name__ == "__main__":
    main()
