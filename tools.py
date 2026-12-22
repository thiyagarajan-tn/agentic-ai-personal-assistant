notes = []

def calculator(expression: str) -> str:
    try:
        return f'Result: {eval(expression, {"__builtins__": {}}, {})}'
    except Exception:
        return 'Sorry, I could not calculate that.'

def add_note(text: str) -> str:
    notes.append(text)
    return f'Note saved: {text}'

def list_notes() -> str:
    return '\n'.join(notes) if notes else 'No notes yet.'
