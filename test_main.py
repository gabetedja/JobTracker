from main import (
    add_application,
    search_application,
    update_status,
    delete_application,
    save_applications,
    load_applications
)

applications = []

# create test applications
add_application(applications, "Krusty Krab", "Fry Cook")
add_application(applications, "Riot Games", "Caster")
add_application(applications, "Intuit", "Data Scientist")
add_application(applications, "Riot Games", "Software Engineer")

# capture IDs
krusty_id = applications[0]["ID"]
riot_id = applications[1]["ID"]
intuit_id = applications[2]["ID"]
riot_swe_id = applications[3]["ID"]

# verify IDs unique
assert len({app["ID"] for app in applications}) == 4

# search tests
assert search_application(applications, riot_id)["Company"] == "Riot Games"
assert search_application(applications, intuit_id)["Company"] == "Intuit"
assert search_application(applications, "invalid-id") is None

# update tests
assert update_status(applications, riot_id, "Interview") is True
assert search_application(applications, riot_id)["Status"] == "Interview"
assert update_status(applications, "invalid-id", "Interview") is False

# verify duplicate companies are independent
assert search_application(applications, riot_swe_id)["Status"] == "Applied"

# Deletion tests
assert delete_application(applications, krusty_id) is True
assert search_application(applications, krusty_id) is None
assert delete_application(applications, krusty_id) is False

# Save/load tests
save_applications(applications, "test_applications.json")
loaded = load_applications("test_applications.json")
assert loaded == applications

print("All tests passed!")