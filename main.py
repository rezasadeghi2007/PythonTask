students = []

while True:
    try:
        count = input("How many students?").strip()
        count = int(count)
        break
    except ValueError:
        print("just Enter number")
    

for student in range(count):
    while True:             
        name = input("Enter student's name:").strip()
        if name.isdigit():
            print("Enter the name without number")
        else:
            break
        
    while True:
        try:
            score = input("Enter the score:").strip()
            score = float(score)
            if score > 20 or score < 0:
                print("score should be between 0 and 20")
            else:
                break
        
        except ValueError:
            print("just enter number")  

    if score >=  18:
        situation = "great"
    elif  15 <= score < 18:
        situation = "good"
    elif 10 <= score < 15:
        situation = "not bad"
    elif score < 10:
        situation = "failed"
                    
    report = {"name":name,"score":score,"situation":situation}
    
    students.append(report)

scores = [student["score"] for student in students]
    
average = sum(scores) / len(scores)
maximum = max(scores)
minimum = min(scores)

print("=======================================") 

passed = 0    
failed = 0

for student in students:
    print(student["name"],student["score"],student["situation"])
    
    if student["score"] >= 10:
        passed += 1
    else:
        failed += 1
        
print("=======================================")        
print(f"number of student:{count}")
print(f"average:{average}")
print(f"highest score:{maximum}")
print(f"lowest score:{minimum}")
print(f"passed student:{passed}")
print(f"failed student:{failed}")
        
        
        
                    
    