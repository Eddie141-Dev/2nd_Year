# # Linear Sort
# numbers = [5, 3, 8, 1, 2, 10, 7]

# n = len(numbers)

# for i in range(n - 1):
#     print("Pass", i + 1)

#     for j in range(n - 1 - i):
#         if numbers[j] > numbers[j + 1]:
#             numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]

#     print(numbers)

# print("Sorted List:", numbers)

# # Selection Sort
# numbers = [5, 3, 8, 1, 2, 7, 10]

# n = len(numbers)

# for i in range(n -1):
#     min_index = i

#     for j in range(i + 1, n):
#         if numbers[j] < numbers[min_index]:
#             min_index = j

#     numbers[i], numbers[min_index] = numbers[min_index], numbers[i]

#     print("Pass", i + 1, ":", numbers)

# print("Sorted List", numbers)

# # Insertion Sort
# numbers = [5, 3, 8, 1, 2, 7, 10]

# n = len(numbers)

# for i in range(1, n):
#     key = numbers[i]
#     j = i - 1

#     while j >= 0 and numbers[j] > key:
#         numbers[j + 1] = numbers[j]
#         j -= 1

#     numbers[j + 1] = key

#     print("Pass", i, ":", numbers)

# print("Sorted List", numbers)
def input_scores():
    scores = []

    for i in range(5):
        while True:
            try:
                score = float(input(f"Enter quiz score {i + 1}: "))

                if 0 <= score <= 100:
                    scores.append(score)
                    break
                else:
                    print("Score must be from 0 to 100.")

            except ValueError:
                print("Invalid input! Enter a number.")

    return scores


def bubble_sort(scores):
    arr = scores.copy()
    n = len(arr)

    print("\n--- BUBBLE SORT ---")

    for i in range(n - 1):
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

        print(f"Pass {i + 1}: {arr}")

    return arr


def selection_sort(scores):
    arr = scores.copy()
    n = len(arr)

    print("\n--- SELECTION SORT ---")

    for i in range(n - 1):
        min_index = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]

    print(f"Pass {i + 1}: {arr}")

    return arr


def insertion_sort(scores):
    arr = scores.copy()
    n = len(arr)

    print("\n--- INSERTION SORT ---")

    for i in range(1, n):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    print(f"Pass {i}: {arr}")

    return arr

def index_element(scores):
    arr = scores.copy()
    n = len(arr)


def main():
    print("STUDENT QUIZ SCORE SORTING SYSTEM")
    scores = input_scores()

    while True:
        print("\nOriginal Scores:", scores)
        print("\n[1] Bubble Sort")
        print("[2] Selection Sort")
        print("[3] Insertion Sort")
        print("[4] Search for a Score")
        print("[5] Compare All Algorithms")
        print("[6] Exit")

        choice = input("Choose an option: ")
        if choice.isdigit():

            if choice == "1":
                result = bubble_sort(scores)
                print("Sorted Scores:", result)

            if choice == "2":
                result = selection_sort(scores)
                print("Sorted Scores:", result)

            if choice == "3":
                result = insertion_sort(scores)
                print("Sorted Scores:", result)

            if choice == "4":
                find = float(input("Enter a score to search: "))
                found = scores.index(find)
                if find in scores:
                    print("Score Found!")
                    print(f"Score: {find}")
                    print(f"Position: {found}")
                else:
                    print("Score not found, try again.")

            if choice == "5":
                bubble = bubble_sort(scores)
                selection = selection_sort(scores)
                insertion = insertion_sort(scores)

                print("\n--- COMPARISON RESULTS ---")
                print("Bubble Sort: ", bubble)
                print("Selection Sort:", selection)
                print("Insertion Sort:", insertion)

                if bubble == selection == insertion:
                    print("All algorithms produced the same result.")
                else:
                    print("Results differ. Check your implementations.")

            if choice == "6":
                print("Program terminated.")
                break

        else:
            print("Invalid choice! Select 1 to 5.")


if __name__ == "__main__":
    main()