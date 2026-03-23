vehicle = "car"
if vehicle == "car":
    print("moves 5 people within the city")
if vehicle == "Bus":
    print("30 people can travel between cities")
if vehicle == "ship":
    print("500 people can travel to another country")
if vehicle == "bicycle":
    print("Only one person can travel")


# the above program is incorrect. every if statement is executed unnecessarily. below is the correct one

company = "google"
print(company)
if company == "google":
    print("is a search engine company")
elif company == "microsoft":
    print("They make windows OS")
elif company == "apple":
    print("they make iphone and macbook")
elif company == "amazon":
    print("they sell goods online")
else:
    print("I am not sure what they do")

# i dont like the above program's output, so refining it as below
company = "amazon"
about_the_company = ""

if company == "google":
    about_the_company = " is a search engine company"
elif company == "microsoft":
    about_the_company = "  makes windows OS"
elif company == "apple":
    about_the_company = "  makes iphone and macbook"
elif company == "amazon":
    about_the_company = "  sells goods online"
else:
    about_the_company = "I am not sure what they do"

print(f"*****{company}  {about_the_company}*****")
# i still dont like the above program'  - i wanted to be able to enter the input
company = input("Enter the company name to see what they do:")
about_the_company = ""

if company == "google":
    about_the_company = " is a search engine company"
elif company == "microsoft":
    about_the_company = "  makes windows OS"
elif company == "apple":
    about_the_company = "  makes iphone and macbook"
elif company == "amazon":
    about_the_company = " sells goods online"
else:
    about_the_company = "Sorry, I am not sure what they do!"

print(f"--{company}  {about_the_company}--")
