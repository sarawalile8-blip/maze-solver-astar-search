from collections import deque

def water_jug(cap1, cap2, target):

    start = (0, 0)
    queue = deque([(start, [start])])
    visited = {start}

    while queue:
        (a, b), path = queue.popleft()

        if a == target or b == target:
            print("Solution Found!")
            for state in path:
                print(state)
            return

        next_states = [
            (cap1, b),          # Fill Jug 1
            (a, cap2),          # Fill Jug 2
            (0, b),             # Empty Jug 1
            (a, 0),             # Empty Jug 2
            (a - min(a, cap2-b), b + min(a, cap2-b)),
            (a + min(b, cap1-a), b - min(b, cap1-a))
        ]

        for state in next_states:
            if state not in visited:
                visited.add(state)
                queue.append((state, path + [state]))

    print("Solution Not Possible")

cap1 = int(input("Enter Jug 1 capacity: "))
cap2 = int(input("Enter Jug 2 capacity: "))
target = int(input("Enter target quantity: "))

water_jug(cap1, cap2, target)