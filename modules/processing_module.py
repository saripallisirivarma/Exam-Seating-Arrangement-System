
import random
from collections import defaultdict

def generate_room_seating(students, rooms, capacity):

    # group by branch
    branch_groups = defaultdict(list)
    for s in students:
        branch_groups[s['branch']].append(s)

    # shuffle each branch
    for group in branch_groups.values():
        random.shuffle(group)

    # mix students (round robin)
    mixed_students = []
    while any(branch_groups.values()):
        for b in list(branch_groups.keys()):
            if branch_groups[b]:
                mixed_students.append(branch_groups[b].pop())

    # assign to rooms
    seating = {}
    index = 0

    for room in rooms:
        seating[room] = []
        for _ in range(capacity):
            if index < len(mixed_students):
                seating[room].append(mixed_students[index])
                index += 1
            else:
                seating[room].append(None)

    return seating
