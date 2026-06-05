def is_passed(student_score, passing_score):
    return student_score >= passing_score

student_score = int(input("Enter student score: "))
passing_score = int(input("Enter passing score: "))

result = is_passed(student_score, passing_score)

print(f"\nPassed: {result}")