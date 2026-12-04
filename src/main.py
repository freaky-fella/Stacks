RAW_MAZE_LOG = """
2026-12-01 10:00:00 | PUSH | (0, 0) | Entered maze at START gate; pushed initial coordinate
2026-12-01 10:00:02 | PUSH | (0, 1) | Moved EAST into open corridor
2026-12-01 10:00:04 | PUSH | (0, 2) | Moved EAST; junction detected (paths: EAST, SOUTH)
2026-12-01 10:00:06 | PUSH | (0, 3) | Moved EAST toward Sector A
2026-12-01 10:00:08 | PUSH | (0, 4) | Moved EAST; narrow hallway
2026-12-01 10:00:10 | PUSH | (1, 4) | Moved SOUTH
2026-12-01 10:00:12 | PUSH | (2, 4) | Moved SOUTH; DEAD END reached (walls on N, E, S)
2026-12-01 10:00:14 | POP | (2, 4) | Backtracking: popped dead-end cell (2, 4)
2026-12-01 10:00:16 | POP | (1, 4) | Backtracking: popped (1, 4)
2026-12-01 10:00:18 | POP | (0, 4) | Backtracking: popped (0, 4)
2026-12-01 10:00:20 | POP | (0, 3) | Backtracking: returned to junction at (0, 2)
2026-12-01 10:00:22 | PUSH | (1, 2) | Moved SOUTH from junction (0, 2)
2026-12-01 10:00:24 | PUSH | (2, 2) | Moved SOUTH
2026-12-01 10:00:26 | PUSH | (3, 2) | Moved SOUTH; junction detected (paths: WEST, SOUTH)
2026-12-01 10:00:28 | PUSH | (3, 1) | Moved WEST into alcove
2026-12-01 10:00:30 | PUSH | (4, 1) | Moved SOUTH; DEAD END reached (blocked by rubble)
2026-12-01 10:00:32 | POP | (4, 1) | Backtracking: popped dead-end cell (4, 1)
2026-12-01 10:00:34 | POP | (3, 1) | Backtracking: returned to junction at (3, 2)
2026-12-01 10:00:36 | PUSH | (4, 2) | Moved SOUTH from junction (3, 2)
2026-12-01 10:00:38 | PUSH | (5, 2) | Moved SOUTH into central chamber
2026-12-01 10:00:40 | PUSH | (5, 3) | Moved EAST across central chamber
2026-12-01 10:00:42 | PUSH | (5, 4) | Moved EAST
2026-12-01 10:00:44 | PUSH | (5, 5) | Moved EAST; junction detected (paths: NORTH, EAST, SOUTH)
2026-12-01 10:00:46 | PUSH | (4, 5) | Moved NORTH from junction (5, 5)
2026-12-01 10:00:48 | PUSH | (3, 5) | Moved NORTH
2026-12-01 10:00:50 | PUSH | (3, 6) | Moved EAST
2026-12-01 10:00:52 | PUSH | (2, 6) | Moved NORTH
2026-12-01 10:00:54 | PUSH | (2, 7) | Moved EAST; DEAD END reached (locked iron gate)
2026-12-01 10:00:56 | POP | (2, 7) | Backtracking: popped dead-end cell (2, 7)
2026-12-01 10:00:58 | POP | (2, 6) | Backtracking: popped (2, 6)
2026-12-01 10:01:00 | POP | (3, 6) | Backtracking: popped (3, 6)
2026-12-01 10:01:02 | POP | (3, 5) | Backtracking: popped (3, 5)
2026-12-01 10:01:04 | POP | (4, 5) | Backtracking: returned to junction at (5, 5)
2026-12-01 10:01:06 | PUSH | (6, 5) | Moved SOUTH from junction (5, 5)
2026-12-01 10:01:08 | PUSH | (7, 5) | Moved SOUTH into Stone Gallery
2026-12-01 10:01:10 | PUSH | (7, 4) | Moved WEST
2026-12-01 10:01:12 | PUSH | (7, 3) | Moved WEST; DEAD END reached (collapsed ceiling)
2026-12-01 10:01:14 | POP | (7, 3) | Backtracking: popped dead-end cell (7, 3)
2026-12-01 10:01:16 | POP | (7, 4) | Backtracking: returned to (7, 5)
2026-12-01 10:01:18 | PUSH | (7, 6) | Moved EAST from (7, 5)
2026-12-01 10:01:20 | PUSH | (7, 7) | Moved EAST; junction detected (paths: EAST, SOUTH)
2026-12-01 10:01:22 | PUSH | (7, 8) | Moved EAST
2026-12-01 10:01:24 | PUSH | (7, 9) | Moved EAST
2026-12-01 10:01:26 | PUSH | (6, 9) | Moved NORTH
2026-12-01 10:01:28 | PUSH | (6, 10) | Moved EAST; DEAD END reached (pitfall trap)
2026-12-01 10:01:30 | POP | (6, 10) | Backtracking: popped dead-end cell (6, 10)
2026-12-01 10:01:32 | POP | (6, 9) | Backtracking: popped (6, 9)
2026-12-01 10:01:34 | POP | (7, 9) | Backtracking: popped (7, 9)
2026-12-01 10:01:36 | POP | (7, 8) | Backtracking: returned to junction at (7, 7)
2026-12-01 10:01:38 | PUSH | (8, 7) | Moved SOUTH from junction (7, 7)
2026-12-01 10:01:40 | PUSH | (9, 7) | Moved SOUTH
2026-12-01 10:01:42 | PUSH | (10, 7) | Moved SOUTH; entered Lower Vault
2026-12-01 10:01:44 | PUSH | (10, 8) | Moved EAST
2026-12-01 10:01:46 | PUSH | (10, 9) | Moved EAST; junction detected (paths: NORTH, SOUTH)
2026-12-01 10:01:48 | PUSH | (9, 9) | Moved NORTH
2026-12-01 10:01:50 | PUSH | (9, 10) | Moved EAST
2026-12-01 10:01:52 | PUSH | (9, 11) | Moved EAST; DEAD END reached (solid obsidian wall)
2026-12-01 10:01:54 | POP | (9, 11) | Backtracking: popped dead-end cell (9, 11)
2026-12-01 10:01:56 | POP | (9, 10) | Backtracking: popped (9, 10)
2026-12-01 10:01:58 | POP | (9, 9) | Backtracking: returned to junction at (10, 9)
2026-12-01 10:02:00 | PUSH | (11, 9) | Moved SOUTH from junction (10, 9)
2026-12-01 10:02:02 | PUSH | (12, 9) | Moved SOUTH
2026-12-01 10:02:04 | PUSH | (12, 10) | Moved EAST
2026-12-01 10:02:06 | PUSH | (12, 11) | Moved EAST; junction detected (paths: EAST, SOUTH)
2026-12-01 10:02:08 | PUSH | (12, 12) | Moved EAST
2026-12-01 10:02:10 | PUSH | (11, 12) | Moved NORTH
2026-12-01 10:02:12 | PUSH | (11, 13) | Moved EAST; DEAD END reached (flooded tunnel)
2026-12-01 10:02:14 | POP | (11, 13) | Backtracking: popped dead-end cell (11, 13)
2026-12-01 10:02:16 | POP | (11, 12) | Backtracking: popped (11, 12)
2026-12-01 10:02:18 | POP | (12, 12) | Backtracking: returned to junction at (12, 11)
2026-12-01 10:02:20 | PUSH | (13, 11) | Moved SOUTH from junction (12, 11)
2026-12-01 10:02:22 | PUSH | (14, 11) | Moved SOUTH
2026-12-01 10:02:24 | PUSH | (14, 12) | Moved EAST into Torchlit Passage
2026-12-01 10:02:26 | PUSH | (14, 13) | Moved EAST
2026-12-01 10:02:28 | PUSH | (14, 14) | Moved EAST; junction detected (paths: NORTH, SOUTH)
2026-12-01 10:02:30 | PUSH | (13, 14) | Moved NORTH
2026-12-01 10:02:32 | PUSH | (13, 15) | Moved EAST; DEAD END reached (rusted portcullis)
2026-12-01 10:02:34 | POP | (13, 15) | Backtracking: popped dead-end cell (13, 15)
2026-12-01 10:02:36 | POP | (13, 14) | Backtracking: returned to junction at (14, 14)
2026-12-01 10:02:38 | PUSH | (15, 14) | Moved SOUTH from junction (14, 14)
2026-12-01 10:02:40 | PUSH | (15, 15) | Moved EAST
2026-12-01 10:02:42 | PUSH | (16, 15) | Moved SOUTH
2026-12-01 10:02:44 | PUSH | (16, 16) | Moved EAST; junction detected (paths: WEST, SOUTH)
2026-12-01 10:02:46 | PUSH | (17, 16) | Moved SOUTH
2026-12-01 10:02:48 | PUSH | (18, 16) | Moved SOUTH
2026-12-01 10:02:50 | PUSH | (18, 15) | Moved WEST; DEAD END reached (spike wall)
2026-12-01 10:02:52 | POP | (18, 15) | Backtracking: popped dead-end cell (18, 15)
2026-12-01 10:02:54 | POP | (18, 16) | Backtracking: popped (18, 16)
2026-12-01 10:02:56 | POP | (17, 16) | Backtracking: returned to junction at (16, 16)
2026-12-01 10:02:58 | PUSH | (16, 17) | Moved EAST from junction (16, 16)
2026-12-01 10:03:00 | PUSH | (17, 17) | Moved SOUTH
2026-12-01 10:03:02 | PUSH | (17, 18) | Moved EAST; junction detected (paths: NORTH, SOUTH)
2026-12-01 10:03:04 | PUSH | (16, 18) | Moved NORTH
2026-12-01 10:03:06 | PUSH | (15, 18) | Moved NORTH; DEAD END reached (sealed stone door)
2026-12-01 10:03:08 | POP | (15, 18) | Backtracking: popped dead-end cell (15, 18)
2026-12-01 10:03:10 | POP | (16, 18) | Backtracking: returned to junction at (17, 18)
2026-12-01 10:03:12 | PUSH | (18, 18) | Moved SOUTH from junction (17, 18)
2026-12-01 10:03:14 | PUSH | (18, 19) | Moved EAST into Final Corridor
2026-12-01 10:03:16 | PUSH | (19, 19) | Reached EXIT portal at (19, 19) — Maze Solved!
"""

class MazeStep:
    def __init__(self, timestamp, coord, event):
        self.timestamp = timestamp
        self.coord = coord
        self.event = event

    def __repr__(self):
        return f"{self.coord} [{self.timestamp}] -> {self.event}"

class MazeNavigator:
    def __init__(self):
        self._path_stack = []       # Active LIFO stack of current maze path
        self._backtrack_stack = []  # Secondary stack holding popped dead end cells
        self.total_records = 0

    def push_step(self, step):
        self._path_stack.append(step)

    def pop_step(self):
        if self.is_empty():
            raise IndexError("Stack is empty: cannot backtrack further.")
        popped = self._path_stack.pop()
        self._backtrack_stack.append(popped)
        return popped

    def peek_current(self):
        return None if self.is_empty() else self._path_stack[-1]

    def load_sample_data(self, raw_text):
        for line in raw_text.strip().splitlines():
            parts = [p.strip() for p in line.split("|")]
            timestamp, operation, coord, event = parts[0], parts[1], parts[2], parts[3]
            self.total_records += 1

            if operation == "PUSH":
                self.push_step(MazeStep(timestamp, coord, event))
            elif operation == "POP":
                self.pop_step()

    def is_empty(self):
        return len(self._path_stack) == 0

    def search_coordinate(self, target_coord):
        for step in reversed(self._path_stack):
            if step.coord == target_coord:
                return step
        return None

    def clear_path(self):
        self._path_stack.clear()
        self._backtrack_stack.clear()

if __name__ == "__main__":
    nav = MazeNavigator()
    nav.load_sample_data(RAW_MAZE_LOG)
    print(f"Replayed {nav.total_records} log records.")
    print(f"Dead ends popped: {len(nav._backtrack_stack)} | Winning path length: {len(nav._path_stack)}")

    while True:
        print("\n========================================")
        print(f" Current Position (Top): {nav.peek_current()}")
        print(f"Active Stack Depth:     {len(nav._path_stack)} cells")
        print("========================================")
        print("1. Move to next cell (push)")
        print("2. Backtrack one step (pop)")
        print("3. Peek at current cell (peek)")
        print("4. Search active path for coordinate (traverse)")
        print("5. Print full winning path (bottom to top)")
        print("6. Exit")

        choice = input("\nChoose an option (1-6): ").strip()

        if choice == "1":
            coord = input("Enter new grid coordinate (e.g., (19, 20)): ").strip()
            event = input("Enter maze event description: ").strip()
            nav.push_step(MazeStep("LIVE", coord, event))
            print(f"-> Pushed {coord} onto path stack.")
        elif choice == "2":
            try:
                removed = nav.pop_step()
                print(f"-> POPPED (Backtracked from): {removed}")
                print(f"-> Now back at: {nav.peek_current()}")
            except IndexError as e:
                print("->", e)
        elif choice == "3":
            print("-> PEEK TOP:", nav.peek_current())
        elif choice == "4":
            target = input("Enter coordinate to search (e.g., (5, 5) or (2, 4)): ").strip()
            result = nav.search_coordinate(target)
            if result:
                print("-> FOUND IN WINNING PATH:", result)
            else:
                print(f"-> {target} is NOT in the active path (either unvisited or already popped as a dead end).")
        elif choice == "5":
            print("\n--- Final Winning Path(START -> EXIT) ---")
            for idx, step in enumerate(nav._path_stack, 1):
                print(f"{idx:02d}. {step}")
        elif choice == "6":
            break
