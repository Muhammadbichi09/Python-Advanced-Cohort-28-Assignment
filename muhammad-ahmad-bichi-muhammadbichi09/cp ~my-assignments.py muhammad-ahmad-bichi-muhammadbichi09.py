import os
from datetime import datetime, timedelta

# Custom exception
class DuplicateVisitorError(Exception):
    pass

def get_last_visitor(file_path):
    """Read the last line of the file to get last visitor and timestamp."""
    if not os.path.exists(file_path) or os.path.getsize(file_path) == 0:
        return None, None
    
    with open(file_path, "r") as file:
        lines = file.readlines()
        if not lines:
            return None, None
        last_line = lines[-1].strip()
        try:
            name, timestamp = last_line.split(" - ")
            timestamp = datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S")
            return name, timestamp
        except ValueError:
            return None, None

def add_visitor(file_path, visitor_name):
    last_name, last_time = get_last_visitor(file_path)

    # Check duplicate
    if visitor_name == last_name:
        raise DuplicateVisitorError(f"Duplicate visitor: {visitor_name}")

    # Check 5-minute gap rule
    if last_time and datetime.now() < last_time + timedelta(minutes=5):
        wait_time = (last_time + timedelta(minutes=5)) - datetime.now()
        print(f"⚠️ Another visitor can enter only after "
              f"{int(wait_time.total_seconds()//60)} minutes "
              f"and {int(wait_time.total_seconds()%60)} seconds.")
        return

    # Add visitor with timestamp
    with open(file_path, "a") as file:
        file.write(f"{visitor_name} - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    print(f"✅ Visitor '{visitor_name}' logged successfully.")

def main():
    file_path = "visitors.txt"
    print("📚 Library Visitor Logging System (type 'exit' to quit)\n")
    
    while True:
        try:
            visitor_name = input("Enter visitor name: ").strip()
            
            if visitor_name.lower() == "exit":
                print("👋 Exiting system. Goodbye!")
                break

            if not visitor_name:
                print("⚠️ Visitor name cannot be empty.")
                continue

            add_visitor(file_path, visitor_name)

        except DuplicateVisitorError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")

if __name__ == "__main__":
    main()