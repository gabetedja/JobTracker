applications = []
                 

def add_application(applications, company, role):
    #implement
    dct = {}
    dct["company"] = company
    dct["role"] = role
    dct["status"] = "Applied"
    applications.append(dct)



    
    
#TESTS
add_application(applications, "Krusty Krab", "Fry Cook")
add_application(applications, "Riot Games", "Caster")
print(applications)
