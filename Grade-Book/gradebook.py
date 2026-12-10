#FILE HEADER
#=================================================================================================
#ITSS 331 - Assignment 4: Student Grade Book Lookup
#Student Name: Mahir Hoque 
#Date Sep. 21st, 2026
#File: grade_book_lookup.py
#
#Description:
#Looks up a student in a gradebook dictionary, If found, reports stats.
#If not found, offers to add the student. Uses: Dictionaries, lists, sum(), len(), max(), sorted()
#=================================================================================================
gradebook = {
    "Haider":[98,78,93],
    "Joy":[73,87,94],
    "Logan":[89,94,100]
}
name = input("Enter a student name:")
if name in gradebook:
    scores = gradebook[name]
    average = sum(scores) / len(scores)
    highest = max (scores)
    above_count = 0
#loops through each score and counts how many are above average
    for s in scores:
        if s > average:
            above_count = above_count + 1
    sorted_scores = sorted(scores, reverse=True)
    print ("Name:", name)
    print("Scores:", scores)
    print("Average:", average)
    print("Highest score:",highest)
    print("Scores above average:", above_count)
    print("Scores highest to lowest:", sorted_scores)
else:
    print(name,"was not found.")
    choice = input("Would you like to add this student? Y/N:")
    if choice.upper() == "Y":
        raw_scores = input ("Enter quiz scores seperated by commas:")
# Splits the input by commas and converts each score from text to an integer
        scores = [int(s) for s in raw_scores.split(",")]
        gradebook[name] = scores
        print(name, "added!")
        average = sum(scores) / len(scores)
        highest = max(scores)
        above_count = 0 
        for s in scores:
            if s > average:
                above_count = above_count + 1
        sorted_scores = sorted(scores, reverse=True)
        print("Name:", name)
        print("Scores:", scores)
        print("Average:", average)
        print("Highest score:", highest)
        print("Scores above average:", above_count)
        print("Scores highest to lowest:", sorted_scores)

