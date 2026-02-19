def display_menu():
    print("\n--- List Operations Menu ---")
    print("1. Insert at beginning")
    print("2. Insert at end")
    print("3. Insert at particular position")
    print("4. Delete from beginning")
    print("5. Delete from end")
    print("6. Delete from particular position")
    print("7. Reverse list")
    print("8. Search element")
    print("9. Display list")
    print("10. Exit")

def insert_begin(my_list, element):
    new_list = [None] * (len(my_list) + 1)
    new_list[0] = element
    for i in range(len(my_list)):
        new_list[i+1] = my_list[i]
    return new_list

def insert_end(my_list, element):
    new_list = [None] * (len(my_list) + 1)
    for i in range(len(my_list)):
        new_list[i] = my_list[i]
    new_list[len(my_list)] = element
    return new_list

def insert_pos(my_list, element, pos):
    if pos < 0 or pos > len(my_list):
        print("Invalid position!")
        return my_list
    new_list = [None] * (len(my_list) + 1)
    for i in range(pos):
        new_list[i] = my_list[i]
    new_list[pos] = element
    for i in range(pos, len(my_list)):
        new_list[i+1] = my_list[i]
    return new_list

def delete_begin(my_list):
    if len(my_list) == 0:
        print("List is empty!")
        return my_list
    print(f"Removed {my_list[0]} from beginning.")
    new_list = [None] * (len(my_list) - 1)
    for i in range(1, len(my_list)):
        new_list[i-1] = my_list[i]
    return new_list

def delete_end(my_list):
    if len(my_list) == 0:
        print("List is empty!")
        return my_list
    print(f"Removed {my_list[-1]} from end.")
    new_list = [None] * (len(my_list) - 1)
    for i in range(len(my_list) - 1):
        new_list[i] = my_list[i]
    return new_list

def delete_pos(my_list, pos):
    if len(my_list) == 0:
        print("List is empty!")
        return my_list
    if pos < 0 or pos >= len(my_list):
        print("Invalid position!")
        return my_list
    print(f"Removed {my_list[pos]} from position {pos}.")
    new_list = [None] * (len(my_list) - 1)
    for i in range(pos):
        new_list[i] = my_list[i]
    for i in range(pos+1, len(my_list)):
        new_list[i-1] = my_list[i]
    return new_list

def reverse_list(my_list):
    new_list = [None] * len(my_list)
    for i in range(len(my_list)):
        new_list[i] = my_list[len(my_list)-1-i]
    return new_list

def search_element(my_list, element):
    found = False
    for i in range(len(my_list)):
        if my_list[i] == element:
            print(f"{element} found at position {i}")
            found = True
            break
    if not found:
        print("Element not found.")

def main():
    my_list = []
    while True:
        display_menu()
        choice = int(input("Enter your choice (1-10): "))
        
        if choice == 1:
            element = input("Enter element: ")
            my_list = insert_begin(my_list, element)
        
        elif choice == 2:
            element = input("Enter element: ")
            my_list = insert_end(my_list, element)
        
        elif choice == 3:
            element = input("Enter element: ")
            pos = int(input("Enter position (starting from 0): "))
            my_list = insert_pos(my_list, element, pos)
        
        elif choice == 4:
            my_list = delete_begin(my_list)
        
        elif choice == 5:
            my_list = delete_end(my_list)
        
        elif choice == 6:
            pos = int(input("Enter position to delete (starting from 0): "))
            my_list = delete_pos(my_list, pos)
        
        elif choice == 7:
            my_list = reverse_list(my_list)
            print("List reversed.")
        
        elif choice == 8:
            element = input("Enter element to search: ")
            search_element(my_list, element)
        
        elif choice == 9:
            print("Current List:", my_list)
        
        elif choice == 10:
            print("Exiting program. Goodbye!")
            break
        
        else:
            print("Invalid choice! Please enter a number between 1 and 10.")

if __name__ == "__main__":
    main()