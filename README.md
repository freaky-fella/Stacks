# Stacks
# Stack Data Structure (`collections.deque`): Maze Backtracking Explorer in Python

**Project Goal:**
> "We are using a Python `collections.deque` as a Stack so the user can backtrack step-by-step out of dead ends while exploring a maze."

---

## 1. Introduction

### Part 1: How a Stack Organizes Data & What Problem It Solves
* **Data Organization:** A stack is a data structure that uses LIFO (Last-In, First-Out) ordering. Elements are added (`append`), inspected (`stack[-1]`), and removed (`pop`) exclusively from one end called the top.
* **Problem It Solves:** It solves state reversal and nested dependency tracking. Whenever a Python program needs to remember a sequence of decisions and unwind them in exact reverse order—such as backing out of a maze dead end or undoing edits—a stack manages the history automatically without manual index tracking or copying full snapshots.

### Part 2: Origins, Earliest Production Use & Environments
* ** Origins (1946):** Computer pioneer **Alan Turing** conceptualized stack operations—calling them *"bury"* and *"unbury"*—in his 1946 Automatic Computing Engine (ACE) report to handle nested subroutine calls and returns.
* **Earliest Verified Production Use (1955–1958):** German computer scientists **Klaus Samelson and Friedrich L. Bauer** invented and patented the stack (calling it an *Operationskeller* or "operational cellar") in 1955–1957. Its earliest verified production deployment was in their **PERM** computer and the **ALGOL 58 / ALGOL 60** compilers at the Technical University of Munich, where it evaluated nested arithmetic expressions and managed recursive procedure calls.
* **Languages & Environments That Use Stacks:**
  * **Python & the CPython VM:** `collections.deque` and `list` for application code, plus the **CPython Frame Evaluation Stack** (tracks active function calls, local variables, and bytecode execution).
  * **Java & the JVM:** `ArrayDeque` and the JVM operand/call stack.
  * **C++:** Standard Template Library `std::stack`.
  * **WebAssembly (Wasm) & Hardware CPUs:** Stack-based virtual machines and hardware stack pointers (`ESP`/`RSP`).

### Part 3: Where `collections.deque` Fits in Python's Data Model
In Python, you can use a standard `list` as a stack (`append()` and `pop()`), **but Python's official documentation recommends `collections.deque` ("double-ended queue")** for dedicated stack and queue operations. Unlike a Python `list` (which is a dynamic contiguous array that occasionally triggers $O(n)$ memory reallocations when growing), `collections.deque` is implemented in C as a **doubly-linked list of fixed-size memory blocks**, guaranteeing strict $O(1)$ pushes and pops from either end.

## Real-World Applications (Apps Everyone Knows)

Stacks power everyday features you use constantly by keeping track of actions in **LIFO (Last-In, First-Out)** order:

* **Web Browsers (Chrome, Safari, Edge — The "Back" Button):** Every link you click pushes (`append`) the new URL onto your tab's navigation stack. Clicking **Back** pops (`pop`) the current page off the top and returns you to the exact previous page.
* **Google Docs, Microsoft Word & VS Code (`Ctrl+Z` / `Cmd+Z` Undo):** Every keystroke, deletion, or formatting edit is pushed onto an Undo Stack. Pressing Undo pops the most recent change and reverses it.

---

## Benefit & Limitation for Our Maze App

* **Benefit — Strict $O(1)$ Constant-Time Backtracking:** Because Python's `collections.deque` is implemented in C as a doubly-linked list of fixed-size memory blocks, pushing a new maze step (`append()`) or retreating from a dead end (`pop()`) runs in guaranteed **$O(1)$ time** with zero array-resizing pauses—even if the explorer walks 100,000 steps deep.
* **Limitation — Slow $O(n)$ Middle Indexing & No Slicing:** A stack restricts access to the **top** element (`path_stack[-1]`). Because `collections.deque` uses linked memory blocks rather than a contiguous array, looking up an arbitrary step in the middle of the path (e.g., `path_stack[42]`) takes **$O(n)$ time**, and slice notation (`path_stack[10:20]`) is not supported.

---


### Stack Method & Operation Inventory

| Method or operation | What it does | Where it appears in our code, if used |
| :--- | :--- | :--- |
| **`push` (`list.append()`)** — *Adding / Inserting* | Adds a new element onto the **top** of the stack in $O(1)$ constant time. | Used in `apply_edit()` (`self._undo_stack.append(...)`), `undo()` (`self._redo_stack.append(...)`), and `redo()` (`self._undo_stack.append(...)`). |
| **`pop` (`list.pop()`)** — *Removing* | Removes and returns the element at the **top** of the stack in $O(1)$ constant time. | Used in `undo()` (`self._undo_stack.pop()`) and `redo()` (`self._redo_stack.pop()`). |
| **`peek` / `top` (`stack[-1]`)** — *Access* | Returns the element at the **top** of the stack without removing or modifying it ($O(1)$). | Used in `peek_undo()` (`return self._undo_stack[-1]`). |
| **`isEmpty` (`len(stack) == 0`)** — *Empty-State Check* | Checks whether the stack has zero elements so the program avoids crashing on `pop` or `peek`. | Used in `is_undo_empty()` (called by `peek_undo()` and `undo()`) and `if not self._redo_stack:` in `redo()`. |
| **`size` (`len(stack)`)** — *Access* | Returns the total count of elements currently stored in the stack ($O(1)$). | Used in `apply_edit()` (`if len(self._undo_stack) >= self._max_history:`) and `is_undo_empty()`. |
| **Traversal (`reversed(stack)`)** — *Traversal* | Walks through every element in the stack from top (most recent) to bottom (oldest) without popping items. | Used in `find_revision_by_keyword()` (`for snapshot in reversed(self._undo_stack):`). |
| **Search (`in` / linear scan)** — *Searching* | Scans elements one by one from top to bottom in $O(n)$ time to locate a matching keyword or item. | Used in `find_revision_by_keyword()` (`if keyword.lower() in snapshot.content.lower():`). |
| **`clear` (`list.clear()`)** — *Clearing* | Removes all elements from the stack at once, resetting it back to an empty state. | Used in `apply_edit()` (`self._redo_stack.clear()`) and `clear_all_history()`. |
| **Bottom Removal (`list.pop(0)`)** — *Removing (Non-Standard)* | Removes the oldest element from the **bottom** of the stack when capacity is hit ($O(n)$). *(Pure stacks only remove from the top.)* | Used in `apply_edit()` (`self._undo_stack.pop(0)`) to enforce `max_history`. |
| **In-Place Update (`stack[i] = val`)** — *Updating* | Overwrites an element directly at a middle index. *(Standard stacks forbid middle updates to preserve LIFO integrity.)* | **Not used** — our code never mutates snapshots in place; edits always push a new `EditSnapshot`. |
| **Middle Insert (`list.insert(i, val)`)** — *Inserting* | Inserts an element into the middle of the structure. *(Standard stacks only insert at the top.)* | **Not used** — all insertions go strictly to the top via `.append()`. |
