while True:    
    try:
        allgrades=[]
        honor_roll=[]
        numberofstudents=int(input("How many students took the test? "))

        if numberofstudents<=0:
            print("There must be at least 0ne student.")
            continue

        for students in range(numberofstudents):
            while True:
                try:
                    grades=int(input(f"Enter the grade of student number {students+1}: "))
                    
                    if grades<0 or grades>100:
                        print("All grades should be in range of 0 to 100")
                        continue

                    allgrades.append(grades)
                    
                    
                    if grades>=90:
                        honor_roll.append(grades)
                    break
                except ValueError:
                    print("All data must be integer!!")
        break
    except ValueError:
        print("All data must be integer!!")

print(f"The Grades on this test were: {allgrades}")
print(f"The Highest score was {max(allgrades)}")
print(f"The Lowest score was {min(allgrades)}")
averagescore=sum(allgrades)/len(allgrades)
print(f"The average score of this class was {averagescore}")
print(f"{len(honor_roll)} high achiving students got Grades above 90 , Here are they're grades: {honor_roll}")

"""
Don't ever make the mistake of writing gradevalues.max() or gradevalues.min() gradevalues.sum()
The write form is min(gradesvalue) ,..."""