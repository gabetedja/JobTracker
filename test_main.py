from main import add_application, display_application, search_application, update_status, delete_application, save_applications

applications = []

#TESTS
add_application(applications, "Krusty Krab", "Fry Cook")
add_application(applications, "Riot Games", "Caster")
add_application(applications, "Intuit", "Data Scientist")
display_application(applications)
#assertions
riot_app = search_application(applications, "Riot Games")
intuit_app = search_application(applications, "Intuit")
assert (riot_app["Company"]) == "Riot Games"
assert (search_application(applications, "riot giames")) == None
assert (intuit_app["Company"]) == "Intuit"
assert (search_application(applications, "Chum Bucket")) == None
assert (update_status(applications, "Riot Games", "Interview")) == True
assert (update_status(applications, "krusty krab", "Rejected")) == True
assert (update_status(applications, "Chum Bucket", "Interview")) == False
display_application(applications)
assert (delete_application(applications, "Krusty Krab")) == True
display_application(applications)
save_applications(applications, "test_applications.json")
assert riot_app["Status"] == "Interview" #this verifies update_status
assert (search_application(applications, "Krusty Krab")) == None
assert (delete_application(applications, "Krusty Krab")) == False