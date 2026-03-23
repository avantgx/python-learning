# contind from controlflow/03loops.py
#I am still not happy. if the user makes mistakes in casing that needs to be corrected MiCroSoft to Microsoft eg

formatted_company_name=""
while True :
    lowercase_companyname=input(" Hello, Enter company name. type exit/quit to quit:").lower()
    about_the_company = ""
     

    if lowercase_companyname in ("exit","quit"): #see how the condition is simplified
        print("Thank you for using the program. Exiting....")
        break

    if lowercase_companyname == "google":
        about_the_company = " is a search engine company"
        formatted_company_name="Google LLC"
    elif lowercase_companyname == "microsoft":
        about_the_company = "  makes windows OS"
        formatted_company_name="Microsoft"

    elif lowercase_companyname == "apple":
        about_the_company = "  makes iphone and macbook"
        formatted_company_name="Apple Computer Inc"

    elif lowercase_companyname == "amazon":
        about_the_company = " sells goods online"
        formatted_company_name="Amazon.com"

    else:
        print(f"{lowercase_companyname}??  - Sorry, I am not sure what they do!")
        continue #Skip the rest of the current loop iteration and immediately start the next iteration.

    print(f"--\033[32m{formatted_company_name} \033[0m {about_the_company}--") #added some color as wqell
