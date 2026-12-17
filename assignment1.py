#Confidential Meeting Room Access System


security_code = int(input("Enter your security code: "))

if security_code == 7788:
    # Condition 2: Check Employee Department
    department = input("Enter your department: ")

    if department.lower() == "finance,IT,HR":

        # Condition 3: Check Access Level
        access_level = int(input("Enter your access level: "))

        if access_level >= 5:
            print("Access Granted! Welcome to the meeting room.")

        else:
            print("Insufficient access level.")

    else:
        print("Access Denied! Department not allowed.")

else:
    print("Invalid security code.")
