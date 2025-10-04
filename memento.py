class Memento:
    def __init__(self, state):
        self.state = state

class Caretaker:
    def __init__(self):
        self.history = []

    def save(self, state):
        # Store a copy of the current state
        self.history.append(Memento(state.copy()))

    def undo(self):
        if self.history:
            return self.history.pop().state
        return None
