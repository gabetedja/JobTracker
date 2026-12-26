from main import add_application, display_application, search_application, update_status, delete_application, save_applications

applications = []

#TESTS
add_application(applications, "Krusty Krab", "Fry Cook")
add_application(applications, "Riot Games", "Caster")
add_application(applications, "Intuit", "Data Scientist")
display_application(applications)
print(search_application(applications, "Riot Games"))
print(search_application(applications, "riot giames"))
print(search_application(applications, "Intuit"))
print(search_application(applications, "Chum Bucket"))
assert (update_status(applications, "Riot Games", "Interview")) == True
assert (update_status(applications, "krusty krab", "Rejected")) == True
assert (update_status(applications, "Chum Bucket", "Interview")) == False
display_application(applications)
assert (delete_application(applications, "Krusty Krab")) == True
display_application(applications)
save_applications(applications, "test_applications.json")