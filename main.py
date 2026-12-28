import json


def add_application(applications, company, role):
    #implement
    dct = {}
    dct["Company"] = company
    dct["Role"] = role
    dct["Status"] = "Applied"
    applications.append(dct)

def display_application(applications):
    for application in applications:
        print("Company: " + application["Company"] + " | " + "Role: " 
              + application["Role"] + " | " + "Status: " 
              + application["Status"])

def search_application(applications, company):
    for application in applications:
        if application["Company"].lower() == company.lower():
            return application
    return None

def update_status(applications, company, new_status):
    for application in applications:
        if application["Company"].lower() == company.lower():
            application["Status"] = new_status
            return True
    return False

#first implementation only works bc global variable, need to be able to input company
def delete_application(applications, company):
    for application in applications:
        if application["Company"].lower() == company.lower():
            applications.remove(application)
            return True
    return False

def save_applications(applications, filename):
    with open(filename, mode="w", encoding="utf-8") as f:
        json.dump(applications, f)

def load_applications(filename):
    try:
        with open(filename, mode="r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def menu(applications):
    while True:
        print("==JOB TRACKER==\n")
        print("Job tracker automatically loads previous data.")
        print("1. Add application")
        print("2. Display applications")
        print("3. Search for application")
        print("4. Update status of application")
        print("5. Delete application")
        print("6. Save applications")
        print("7. Close the program")

        choice = input("Select your choice: ")

        if choice == "1":
            added_company = input("What company are you applying to?: ") 
            added_role = input("What role are you applying to at the company?: ")
            add_application(applications, added_company, added_role)
            print("Added!")
        elif choice == "2":
            display_application(applications)
        elif choice == "3":
            searched_company = input("What company are you searching for?: ")
            print(search_application(applications, searched_company))
        elif choice == "4":
            updated_company = input("What company would you like to update?: ")
            updated_status = input("What is your new status?: ")
            update_status(applications, updated_company, updated_status)
            print("Updated!")
        elif choice == "5":
            deleted_company = input("What company would you like to delete " \
            "your application at?: ")
            delete_application(applications, deleted_company)
            print("Application deleted!")
        elif choice == "6":
            save_applications(applications, "applications.json")
            print("Applications saved!")
        elif choice == "7":
            print ("Goodbye!")
            break
        else:
            print("Invalid choice! Try again.")
       
if __name__ == "__main__":
    applications = load_applications("applications.json")
    menu(applications)



    
    

