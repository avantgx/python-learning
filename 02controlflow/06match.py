company_name=input("Enter company : ").lower()

match company_name:
    case "amazon":
        print("sells goods online")
    case "google":
        print("you can search web")
    case "apple":
        print("makes iPhone")
    case _:
        print("Not sure of that company")

