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



    
    
#TESTS
add_application(applications, "Krusty Krab", "Fry Cook")
add_application(applications, "Riot Games", "Caster")
add_application(applications, "Intuit", "Data Scientist")
display_application(applications)
print(search_application(applications, "Riot Games"))
print(search_application(applications, "riot games"))
print(search_application(applications, "Intuit"))
print(search_application(applications, "Chum Bucket"))
