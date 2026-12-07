import os
from datetime import datetime


class JournalManager:
    """Manages personal journal entries stored in a text file."""

    def __init__(self, filename="journal.txt"):
        # Ensure the program operates only on .txt files
        if not filename.endswith(".txt"):
            raise ValueError("Invalid file format. Only .txt files are supported.")
        self.filename = filename

    def add_entry(self, entry_text):
        """Appends a new timestamped journal entry to the file."""
        if not entry_text.strip():
            print("\nError: Journal entry cannot be empty.")
            return

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        formatted_entry = f"[{timestamp}]\n{entry_text.strip()}\n\n"

        try:
            # 'a' mode creates the file if it doesn't exist and appends to the end
            with open(self.filename, "a", encoding="utf-8") as file:
                file.write(formatted_entry)
            print("\nEntry added successfully!")
        except PermissionError:
            print("\nError: Permission denied. Cannot write to the journal file.")
        except IOError as e:
            print(f"\nError: An I/O error occurred while saving the entry: {e}")

    def view_entries(self):
        """Reads and displays all journal entries from the file."""
        try:
            # 'r' mode raises FileNotFoundError if journal.txt does not exist
            with open(self.filename, "r", encoding="utf-8") as file:
                content = file.read().strip()

            if not content:
                print("\nNo journal entries found. Start by adding a new entry!")
            else:
                print("\nYour Journal Entries:")
                print("-" * 30)
                print(content)
        except FileNotFoundError:
            print("\nError: The journal file does not exist. Please add a new entry first.")
        except PermissionError:
            print("\nError: Permission denied. Cannot read the journal file.")

    def search_entries(self, keyword):
        """Searches for a keyword or date across all journal entries."""
        if not keyword.strip():
            print("\nError: Search keyword cannot be empty.")
            return

        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                content = file.read().strip()

            if not content:
                print("\nNo journal entries found. Start by adding a new entry!")
                return

            # Split entries by double newline separator
            entries = content.split("\n\n")
            matches = [
                entry for entry in entries if keyword.lower() in entry.lower()
            ]

            if matches:
                print("\nMatching Entries:")
                print("-" * 30)
                print("\n\n".join(matches))
            else:
                print(f"\nNo entries were found for the keyword: {keyword}.")
        except FileNotFoundError:
            print("\nError: The journal file does not exist. Please add a new entry first.")
        except PermissionError:
            print("\nError: Permission denied. Cannot search the journal file.")

    def delete_entries(self):
        """Deletes the journal file after user confirmation."""
        if not os.path.exists(self.filename):
            print("\nNo journal entries to delete.")
            return

        confirmation = input("\nAre you sure you want to delete all entries? (yes/no): ").strip().lower()
        if confirmation == "yes":
            try:
                os.remove(self.filename)
                print("\nAll journal entries have been deleted.")
            except PermissionError:
                print("\nError: Permission denied. Cannot delete the journal file.")
            except OSError as e:
                print(f"\nError: Could not delete the file: {e}")
        else:
            print("\nDeletion cancelled.")

    def initialize_with_exclusive_mode(self):
        """Demonstrates 'x' (exclusive creation) mode safely."""
        try:
            with open(self.filename, "x", encoding="utf-8") as file:
                file.write("")
        except FileExistsError:
            # Expected if journal.txt already exists
            pass


def main():
    manager = JournalManager("journal.txt")

    while True:
        print("\nWelcome to Personal Journal Manager!")
        print("Please select an option:\n")
        print("1. Add a New Entry")
        print("2. View All Entries")
        print("3. Search for an Entry")
        print("4. Delete All Entries")
        print("5. Exit")

        choice = input("\nUser Input:\n").strip()

        if choice == "1":
            entry = input("\nEnter your journal entry:\n")
            manager.add_entry(entry)
        elif choice == "2":
            manager.view_entries()
        elif choice == "3":
            keyword = input("\nEnter a keyword or date to search: ")
            manager.search_entries(keyword)
        elif choice == "4":
            manager.delete_entries()
        elif choice == "5":
            print("\nThank you for using Personal Journal Manager. Goodbye!")
            break
        else:
            print("\nInvalid option. Please select a valid option from the menu.")


if __name__ == "__main__":
    main()
