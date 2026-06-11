# ==========================
# Q9 API Call
# ==========================
# Q9. Call this API and filter results: (3 Marks)
# URL: https://jsonplaceholder.typicode.com/users
# • Print details of users from city 'Gwenborough' only
# • For each user print: Name, Email, Phone, Company name
# • Check status code == 200 before processing
# • Handle all exceptions properly

import requests

url = "https://jsonplaceholder.typicode.com/users"

try:

    response = requests.get(url)

    if response.status_code == 200:

        users = response.json()

        for user in users:

            if user["address"]["city"] == "Gwenborough":

                print("Name :", user["name"])
                print("Email :", user["email"])
                print("Phone :", user["phone"])
                print("Company :", user["company"]["name"])
                print("-" * 30)

    else:
        print("Status Code:", response.status_code)

except Exception as e:
    print("Error:", e)

finally:
    print("API Processing Completed")