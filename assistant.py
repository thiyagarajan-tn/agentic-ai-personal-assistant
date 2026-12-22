"""Simple agentic personal assistant: plans a task, picks a tool, responds."""
from tools import calculator, add_note, list_notes

def agent(query: str) -> str:
    q = query.lower()
    if q.startswith('calculate'):
        return calculator(query.replace('calculate', '').strip())
    if q.startswith('note'):
        return add_note(query.replace('note', '', 1).strip())
    if 'notes' in q:
        return list_notes()
    return f"I understood: '{query}'. Try: 'calculate 12*8', 'note buy milk', or 'show notes'."

if __name__ == '__main__':
    print('Personal Assistant ready. Type exit to quit.')
    while True:
        user = input('You: ')
        if user.lower() == 'exit':
            break
        print('Assistant:', agent(user))
