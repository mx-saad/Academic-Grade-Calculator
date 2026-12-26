#### while true loop so it restarts
while True:
    print("Welcome to the Grading System Calculator!\n")

    a = int(input("Select type of grading system: \n" \
    "1 - A, B, C, D, F\n" \
        "2 - Pass/Fail Grading System\n" \
            "3 - A1, A2, B1, B2, C1, C2, D, E1, E2\n"\
                "4 - A+, A, A-, B+, B, B-, C+, C, C-, D+, D, D-, F\n"\
                    "Enter your choice(in 1-4): "))
    print("You selected grading system:", a)

    #### error system 5 was asking marks first so check 1 to 4 here
    if a < 1 or a > 4:
        print("Invalid grading system. Please choose 1-4.\n")
        continue
    ####

    s = input("Do you want to calculate for Single Subject or Multiple Subjects? (Enter s for Single and m for Multiple): ").strip().lower()

    #### wrong s or m restarted everything so just ask again till s or m
    while s != "s" and s != "m":
        print("Invalid input. Please enter 's' for Single or 'm' for Multiple.")
        s = input("Do you want to calculate for Single Subject or Multiple Subjects? (Enter s for Single and m for Multiple): ").strip().lower()
    ####

    if s == "m":
        n = int(input("Enter number of subjects: "))

        #### error 0 subjects crashed divide by 0 so check n
        if n <= 0:
            print("Number of subjects must be more than 0. Starting again...\n")
            continue
        ####

        i = 0
        total_max = 0
        total_acc = 0
        while i < n:
            max_marks = float(input(f"Enter maximum marks for subject {i + 1}: "))
            acc_marks = float(input(f"Enter obtained marks for subject {i + 1}: "))

            #### error max 0 crashed and marks over max or below 0 worked so check and redo same subject
            if max_marks <= 0 or acc_marks < 0 or acc_marks > max_marks:
                print("Invalid marks. Maximum marks must be more than 0, and obtained marks must be between 0 and maximum marks. Try again.\n")
                continue
            ####

            #### long decimals so round to 2 when saving so grade matches whats shown
            percentage = round((acc_marks / max_marks) * 100, 2)
            ####
            print("Percentage for subject : ", percentage)
            total_max += max_marks
            total_acc += acc_marks
            i += 1

        #### error expected expression prints werent indented
        print("Total Maximum Marks: ", total_max)
        print("Total Obtained Marks: ", total_acc)
        #### error grade was using last subject so save overall percentage
        percentage = round((total_acc / total_max) * 100, 2)
        print("Overall Percentage: ", percentage)
        ####

    elif s == "s":
        max_marks = float(input("Enter maximum marks for subject : "))
        acc_marks = float(input("Enter obtained marks for subject : "))

        #### error max 0 crashed and marks over max or below 0 worked so check and start again
        if max_marks <= 0 or acc_marks < 0 or acc_marks > max_marks:
            print("Invalid marks. Maximum marks must be more than 0, and obtained marks must be between 0 and maximum marks. Starting again...\n")
            continue
        ####

        #### long decimals so round to 2 when saving so grade matches whats shown
        percentage = round((acc_marks / max_marks) * 100, 2)
        ####
        print("Percentage for subject : ", percentage)

    if a == 1:
        if percentage >= 90:
            print("Grade: A")
        elif percentage >= 80:
            print("Grade: B")
        elif percentage >= 70:
            print("Grade: C")
        elif percentage >= 33:
            print("Grade: D")
        else:
            print("Grade: F")
    elif a == 2:
        if percentage >= 33:
            print("Grade: Pass")
        else:
            print("Grade: Fail")

    #### system 3 a1 to e2 cutoffs
    elif a == 3:
        if percentage > 90:
            print("Grade: A1")
        elif percentage > 80:
            print("Grade: A2")
        elif percentage > 70:
            print("Grade: B1")
        elif percentage > 60:
            print("Grade: B2")
        elif percentage > 50:
            print("Grade: C1")
        elif percentage > 40:
            print("Grade: C2")
        elif percentage >= 33:
            print("Grade: D - Minimum pass")
        elif percentage > 20:
            print("Grade: E1 - Fail (Compartment)")
        else:
            print("Grade: E2 - Fail (Essential Repeat)")
    ####

    #### system 4 a+ to f cutoffs
    elif a == 4:
        if percentage >= 97:
            print("Grade: A+")
        elif percentage >= 93:
            print("Grade: A")
        elif percentage >= 90:
            print("Grade: A-")
        elif percentage >= 87:
            print("Grade: B+")
        elif percentage >= 83:
            print("Grade: B")
        elif percentage >= 80:
            print("Grade: B-")
        elif percentage >= 77:
            print("Grade: C+")
        elif percentage >= 73:
            print("Grade: C")
        elif percentage >= 70:
            print("Grade: C-")
        elif percentage >= 67:
            print("Grade: D+")
        elif percentage >= 63:
            print("Grade: D")
        elif percentage >= 60:
            print("Grade: D-")
        else:
            print("Grade: F")
    ####

    print("\nThank you for using the Grading System Calculator!")
    print()
    response = input("would you like exit this calculator? (y/n): ").strip().lower()

    #### wrong answer restarted everything so keep asking till y or n
    #### strip so spaces dont count
    while response != "y" and response != "n":
        print("Invalid input. Please enter y or n.")
        response = input("would you like exit this calculator? (y/n): ").strip().lower()
    ####

    if response == "y":
        print("Exiting the calculator. Goodbye!")
        exit()
    else:
        #### restart msg loop at top does the restart
        print("Restarting the calculator...\n")
        ####
