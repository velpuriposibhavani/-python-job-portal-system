import re

jobs = []
users = []

# Register Function
def register():

    name = input("Enter Name: ")
    email = input("Enter Email: ")

    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    if re.match(pattern, email):

        users.append({"name": name, "email": email})

        file = open("users.txt", "a")
        file.write(name + "," + email + "\n")
        file.close()

        print("Registration Successful")

    else:
        print("Invalid Email")


# Post Job Function
def post_job():

    title = input("Enter Job Title: ")
    company = input("Enter Company Name: ")

    try:
        salary = int(input("Enter Salary: "))
    except:
        print("Invalid Salary")
        return

    location = input("Enter Location: ")

    job = {
        "title": title,
        "company": company,
        "salary": salary,
        "location": location
    }

    jobs.append(job)

    file = open("jobs.txt", "a")
    file.write(title + "," + company + "," + str(salary) + "," + location + "\n")
    file.close()

    print("Job Posted Successfully")


# View Jobs
def view_jobs():

    if len(jobs) == 0:
        print("No Jobs Available")
        return

    for job in jobs:

        print("Title:", job["title"])
        print("Company:", job["company"])
        print("Salary:", job["salary"])
        print("Location:", job["location"])
        print("----------------------")


# Salary Filter
def salary_filter():

    try:
        min_salary = int(input("Enter Minimum Salary: "))
        max_salary = int(input("Enter Maximum Salary: "))
    except:
        print("Invalid Salary Input")
        return

    for job in jobs:

        if min_salary <= job["salary"] <= max_salary:

            print(job["title"], job["company"], job["salary"])


# Apply Job
def apply_job():

    title = input("Enter Job Title to Apply: ")

    for job in jobs:

        if job["title"].lower() == title.lower():

            file = open("applications.txt", "a")
            file.write(title + "\n")
            file.close()

            print("Application Submitted")
            return

    print("Job Not Found")


# Main Menu
while True:

    print("\n----- JOB PORTAL SYSTEM -----")
    print("1 Register")
    print("2 Post Job")
    print("3 View Jobs")
    print("4 Salary Filter")
    print("5 Apply Job")
    print("6 Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        register()

    elif choice == "2":
        post_job()

    elif choice == "3":
        view_jobs()

    elif choice == "4":
        salary_filter()

    elif choice == "5":
        apply_job()

    elif choice == "6":
        print("Thank You")
        break

    else:
        print("Invalid Choice")