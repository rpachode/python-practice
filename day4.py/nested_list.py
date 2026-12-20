student = []
if __name__ == '__main__':
    for _ in range(int(input())):
        name = input()
        score = float(input())
        student.append([name, score])
    
    grade = [score for name, score in student]
    grade = sorted(set(grade))
    second_lowest = grade[1]
    
    names = []
    for name, score in student:
        if score == second_lowest:
            names.append(name)
            
    names.sort()
    for name in names:
        print(name)
