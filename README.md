# Stacks
# Stack Data Structure (`collections.deque`): Maze Backtracking Explorer in Python

**Project Goal:**
> "We’re using a **Python `collections.deque` as a Stack** so the user can **backtrack step-by-step out of dead ends while exploring a maze**."

---

## 1. Introduction Slides

### Slide 1: How a Stack Organizes Data & What Problem It Solves
* **Data Organization:** A stack is a linear data structure that enforces **LIFO (Last-In, First-Out)** ordering. Elements are added (`append`), inspected (`stack[-1]`), and removed (`pop`) exclusively from one end called the **top**.
* **Problem It Solves:** It solves **state reversal and nested dependency tracking**. Whenever a Python program needs to remember a sequence of decisions and unwind them in exact reverse order—such as backing out of a maze dead end or undoing edits—a stack manages the history automatically without manual index tracking or copying full snapshots.

### Slide 2: Origins, Earliest Production Use & Environments
* **Theoretical Origins (1946):** Computer pioneer **Alan Turing** first conceptualized stack operations—calling them *"bury"* and *"unbury"*—in his 1946 Automatic Computing Engine (ACE) report to handle nested subroutine calls and returns.
* **Earliest Verified Production Use (1955–1958):** German computer scientists **Klaus Samelson and Friedrich L. Bauer** invented and patented the stack (calling it an *Operationskeller* or "operational cellar") in 1955–1957. Its earliest verified production deployment was in their **PERM** computer and the **ALGOL 58 / ALGOL 60** compilers at the Technical University of Munich, where it evaluated nested arithmetic expressions and managed recursive procedure calls.
* **Languages & Environments That Use Stacks:**
  * **Python & the CPython VM:** `collections.deque` and `list` for application code, plus the **CPython Frame Evaluation Stack** (tracks active function calls, local variables, and bytecode execution).
  * **Java & the JVM:** `ArrayDeque` and the JVM operand/call stack.
  * **C++:** Standard Template Library `std::stack`.
  * **WebAssembly (Wasm) & Hardware CPUs:** Stack-based virtual machines and hardware stack pointers (`ESP`/`RSP`).

### Slide 3: Where `collections.deque` Fits in Python's Data Model
In Python, you can use a standard `list` as a stack (`append()` and `pop()`), **but Python's official documentation recommends `collections.deque` ("double-ended queue")** for dedicated stack and queue operations. Unlike a Python `list` (which is a dynamic contiguous array that occasionally triggers $O(n)$ memory reallocations when growing), `collections.deque` is implemented in C as a **doubly-linked list of fixed-size memory blocks**, guaranteeing strict $O(1)$ pushes and pops from either end.

```text
object
 └── collections.abc.Iterable
      └── collections.abc.Reversible
           └── collections.abc.Collection
                └── collections.abc.Sequence
                     └── collections.abc.MutableSequence
                          └── collections.deque   <-- OUR STRUCTURE (C-backed doubly-linked block queue)
