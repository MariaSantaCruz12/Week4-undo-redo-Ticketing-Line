# Import the Node class you created in node.py
from node import Node

# Implement your Stack class here
class Stack:
    def __init__(self):
        self.top = None

    def push(self, value):
        new_node = Node(value)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if self.top is None:
            return None

        removed_node = self.top
        self.top = removed_node.next
        return removed_node.value

    def peek(self):
        if self.top is None:
            return None

        return self.top.value

    def print_stack(self):
        current = self.top
        if current is None:
            print("Stack is empty")
            return

        while current is not None:
            print(f"- {current.value}")
            current = current.next

def run_undo_redo():
    undo_stack = Stack()
    redo_stack = Stack()

    while True:
        print("\n--- Undo/Redo Manager ---")
        print("1. Perform action")
        print("2. Undo")
        print("3. Redo")
        print("4. View Undo Stack")
        print("5. View Redo Stack")
        print("6. Exit")
        choice = input("Select an option: ").strip()

        if choice == "1":
            action = input("Describe the action (e.g., Insert 'a'): ").strip()
            if not action:
                print("Please describe the action.")
                continue

            undo_stack.push(action)
            redo_stack = Stack()
            print(f"Action performed: {action}")

        elif choice == "2":
            action = undo_stack.pop()
            if action is None:
                print("No actions to undo")
            else:
                redo_stack.push(action)
                print(f"Undid action: {action}")

        elif choice == "3":
            action = redo_stack.pop()
            if action is None:
                print("No actions to redo")
            else:
                undo_stack.push(action)
                print(f"Redid action: {action}")

        elif choice == "4":
            print("\nUndo Stack:")
            undo_stack.print_stack()

        elif choice == "5":
            print("\nRedo Stack:")
            redo_stack.print_stack()

        elif choice == "6":
            print("Exiting Undo/Redo Manager.")
            break

        else:
            print("Invalid option.")
    # Create instances of the Stack class for undo and redo
    

if __name__ == "__main__":
    run_undo_redo()