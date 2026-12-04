# Stacks - Slides [https://docs.google.com/presentation/d/1MfsLDa3i72IpL9Hl5eZQZl0njWq_QV5n-eOMHYY090c/edit?slide=id.p1#slide=id.p1](https://docs.google.com/presentation/d/1Cvv3RF2vVHj2aIEOfs5ZzVVYEpdB5muSSh04pg9peNs/edit?usp=sharing)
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
| **Push (`append()`)** | Adds a new edit onto the top of the stack. | `apply_edit()`, `undo()`, and `redo()` |
| **Pop (`pop()`)** | Removes and returns whatever edit is on top of the stack. | `undo()` and `redo()` |
| **Peek (`stack[-1]`)** | Checks the top edit without taking it off the stack. | `peek_undo()` |
| **Empty Check (`len() == 0`)** | Checks if the stack has nothing in it so the app doesn't crash when undoing or peeking. | `is_undo_empty()` and `redo()` |
| **Size (`len()`)** | Counts how many edits are currently saved in the stack. | `apply_edit()` (to check if we hit the 100-item limit) |
| **Traversal (`reversed()`)** | Loops through the stack from newest edit to oldest without deleting anything. | `find_revision_by_keyword()` |
| **Search (`in`)** | Looks through the saved edits one by one to find a matching word. | `find_revision_by_keyword()` |
| **Clear (`clear()`)** | Wipes everything out of the stack at once. | `apply_edit()` (clears redo history) and `clear_all_history()` |
| **Bottom Removal (`pop(0)`)** | Deletes the oldest edit at the very bottom when the stack hits 100 items. | `apply_edit()` |
| **Updating (`stack[i] = val`)** | Edits an item directly in the middle of the list. | **Not used** — stacks only change from the top, so we always push a new snapshot instead. |
| **Middle Insert (`insert()`)** | Adds an item into the middle of the list. | **Not used** — new edits always go on top with `append()`. |
