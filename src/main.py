from datetime import datetime

class EditSnapshot:
    def __init__(self, revision_id, content, action_label):
        self.revision_id = revision_id
        self.content = content
        self.action_label = action_label
        self.timestamp = datetime.now().strftime("%H:%M:%S")

    def __repr__(self):
        return f"[Rev #{self.revision_id} | {self.timestamp}] {self.action_label}: '{self.content}'"

class DocumentEditor:
    def __init__(self, max_history=100):
        self._undo_stack = []   # Primary LIFO stack for past states
        self._redo_stack = []   # Secondary LIFO stack for undone states
        self._max_history = max_history
        self.current_state = EditSnapshot(0, "", "Initial Blank Document")

    # 1. Push onto Undo Stack (with capacity enforcement)
    def apply_edit(self, new_content, action_label="Text Edit"):
        if len(self._undo_stack) >= self._max_history:
            self._undo_stack.pop(0)  # Drop oldest revision if at capacity

        self._undo_stack.append(self.current_state)
        self._redo_stack.clear()     # New branch invalidates forward redo history
        next_id = self.current_state.revision_id + 1
        self.current_state = EditSnapshot(next_id, new_content, action_label)

    # 2. Load 100 sample records
    def load_sample_data(self):
        for i in range(1, 101):
            self.apply_edit(f"Document paragraph {i} content.", f"Insert Line {i}")

    # 3. Peek at top of Undo Stack without mutating
    def peek_undo(self):
        if self.is_undo_empty():
            return None
        return self._undo_stack[-1]

    # 4. Pop from Undo Stack & Push current state onto Redo Stack
    def undo(self):
        if self.is_undo_empty():
            raise IndexError("Cannot undo: undo stack is empty.")
        self._redo_stack.append(self.current_state)
        self.current_state = self._undo_stack.pop()
        return self.current_state

    # 5. Pop from Redo Stack & Push current state back onto Undo Stack
    def redo(self):
        if not self._redo_stack:
            raise IndexError("Cannot redo: redo stack is empty.")
        self._undo_stack.append(self.current_state)
        self.current_state = self._redo_stack.pop()
        return self.current_state

    # 6. Empty state, Traversal, Search & Clear
    def is_undo_empty(self):
        return len(self._undo_stack) == 0

    def find_revision_by_keyword(self, keyword):
        # Traverses top-to-bottom (most recent first) in O(n) time
        for snapshot in reversed(self._undo_stack):
            if keyword.lower() in snapshot.content.lower():
                return snapshot
        return None

    def clear_all_history(self):
        self._undo_stack.clear()
        self._redo_stack.clear()
