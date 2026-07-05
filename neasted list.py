if __name__ == '__main__':
    students = []

    # Read the number of students
    for _ in range(int(input())):
        name = input()
        score = float(input())
        students.append([name, score])

    # Get all unique scores and sort them
    scores = sorted(set(score for name, score in students))

    # Find the second lowest score
    second_lowest = scores[1]

    # Get names of students with the second lowest score
    result = [name for name, score in students if score == second_lowest]

    # Print names in alphabetical order
    for name in sorted(result):
        print(name)