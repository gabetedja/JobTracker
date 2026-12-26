import json
applications = []
                 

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

    


    
    
#TESTS
add_application(applications, "Krusty Krab", "Fry Cook")
add_application(applications, "Riot Games", "Caster")
add_application(applications, "Intuit", "Data Scientist")
display_application(applications)
print(search_application(applications, "Riot Games"))
print(search_application(applications, "riot giames"))
print(search_application(applications, "Intuit"))
print(search_application(applications, "Chum Bucket"))
print(update_status(applications, "Riot Games", "Interview"))
print(update_status(applications, "krusty krab", "Rejected"))
print(update_status(applications, "Chum Bucket", "Interview"))
display_application(applications)
print(delete_application(applications, "Krusty Krab"))
display_application(applications)
save_applications(applications, "applications.json")