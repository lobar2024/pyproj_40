from abc import ABC, abstractmethod

class Command(ABC):
    @abstractmethod
    def execute(self): pass
    @abstractmethod
    def undo(self): pass

class TextEditor:
    def __init__(self): self.text = ""
    def __str__(self):  return f'"{self.text}"'

class InsertCommand(Command):
    def __init__(self, editor, text):
        self.editor = editor
        self.text   = text
    def execute(self): self.editor.text += self.text
    def undo(self):    self.editor.text = self.editor.text[:-len(self.text)]

class DeleteCommand(Command):
    def __init__(self, editor, n):
        self.editor  = editor
        self.n       = n
        self._deleted = ""
    def execute(self):
        self._deleted = self.editor.text[-self.n:]
        self.editor.text = self.editor.text[:-self.n]
    def undo(self):
        self.editor.text += self._deleted

class CommandHistory:
    def __init__(self): self._history = []

    def execute(self, cmd):
        cmd.execute()
        self._history.append(cmd)

    def undo(self):
        if self._history:
            self._history.pop().undo()

if __name__ == "__main__":
    editor  = TextEditor()
    history = CommandHistory()

    history.execute(InsertCommand(editor, "Salom "))
    history.execute(InsertCommand(editor, "Dunyo!"))
    print(editor)           # "Salom Dunyo!"

    history.execute(DeleteCommand(editor, 6))
    print(editor)           # "Salom "

    history.undo()          # DeleteCommand bekor
    print(editor)           # "Salom Dunyo!"

    history.undo()          # oxirgi Insert bekor
    print(editor)           # "Salom "
