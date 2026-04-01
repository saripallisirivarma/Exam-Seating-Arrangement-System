
def print_seating(seating):
    for room, students in seating.items():
        print(f"\nRoom {room}:")

        for s in students:
            if s:
                print(f"{s['name']} ({s['branch']})")
            else:
                print("Empty")
