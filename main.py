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
       
if __name__ == "__main__":
    applications = load_applications("applications.json")



    
    

