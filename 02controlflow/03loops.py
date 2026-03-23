#simple while loop - explains what is loop

count=1;

while count<100:
    print(count)
    count=count+1

#reducing manual effort example

count=1
while count<100:
    printer_count=1
    while printer_count <=count:
        print("*",end="")
        printer_count+=1
    print()#newline
    count+=1
# *
# **
# ***
# ****
# *****
# ******
# *******
# ********
# *********
# **********
# ***********


#the above prg worked but i didnt like it much- for readability . so

for i in range(1,10): # range with start stop param
    for j in range (i):#range with just one stop param
        print("O",end="")
    print()
    #for is -- auto increment no explicit incr needed

  #now show for loop with 3 params - 1,3,5,8 eg
  # 

for i in range(1,10,2):
    print(i)


for i in range(20,0,-3): #even can be used this way for  decrementing  (REVERSE LOOPING)
    print(i)


#In Python, _ means "I don't care about this value". SO

for   _ in range(5):
    print("Hello")

#now  - the program can be made so simple using some features. an example below
#the same prog is made simple with *[number] means repeat that [number] times
#BUT IT IS OKAY IF YOU DONT WRITE LIKE THIS. EVENTUALLY U WILL LEARN. DONT WORRY MUCH ABOUT THIS FOR NOW.

for i in range(1, 10):
    print("*" * i)



#now something interesting
print("-"*10)

for i in range(10,0,-1):
        print("0" * i)


#a real useful simple case of using loop
company_name=""
while company_name != "exit":
    company_name=input("Enter company name. type exit to quit:")
    about_the_company = ""

    if company_name == "google":
        about_the_company = " is a search engine company"
    elif company_name == "microsoft":
        about_the_company = "  makes windows OS"
    elif company_name == "apple":
        about_the_company = "  makes iphone and macbook"
    elif company_name == "amazon":
        about_the_company = " sells goods online"
    elif company_name=="exit":
        about_the_company="Thank you for using the program. Exiting...."
    else:
        about_the_company = f"{company_name}??  - Sorry, I am not sure what they do!"

    print(f"--{company_name}  {about_the_company}--")

#the above code works but it has two issues. in the else case, company name comes 2 times.
#caps user input is not recognized Google GOOGLE will be an issue
#correcting those two
#also a third one is an enhancement user should be able to quit by typing quit or exit
#also Cmd + / comment selection vscode shortcut


company_name=""
while company_name != "exit" and company_name!="quit": #added quit condition ( deliberate error - OR will result in finite loop. Explain and use AND)
   #ctrl C in vs code to break the loop if OR is accidently put in above condition
    company_name=input("Enter company name (small or caps). type exit to quit:").lower()
    about_the_company = ""

    if company_name == "google":
        about_the_company = " is a search engine company"
    elif company_name == "microsoft":
        about_the_company = "  makes windows OS"
    elif company_name == "apple":
        about_the_company = "  makes iphone and macbook"
    elif company_name == "amazon":
        about_the_company = " sells goods online"
    elif company_name=="exit"  or company_name== "quit":
        about_the_company="Thank you for using the program. Exiting...."
    else:
        print(f"{company_name}??  - Sorry, I am not sure what they do!")
        continue #Skip the rest of the current loop iteration and immediately start the next iteration.

    print(f"--{company_name}  {about_the_company}--")

#still one issue if I enter Google I need to see Google in print stmt, not google 
#also improving the quit logic to use case insensitiveness 

company_name=""
while True :
    company_name=input(" Hello, Enter company name (small or caps). type exit/quit to quit:") 
    about_the_company = ""
    lowercase_companyname=company_name.lower()

    if lowercase_companyname=="exit" or lowercase_companyname=="quit":
        print("Thank you for using the program. Exiting....")
        break

    if lowercase_companyname == "google":
        about_the_company = " is a search engine company"
    elif lowercase_companyname == "microsoft":
        about_the_company = "  makes windows OS"
    elif lowercase_companyname == "apple":
        about_the_company = "  makes iphone and macbook"
    elif lowercase_companyname == "amazon":
        about_the_company = " sells goods online"
     
    else:
        print(f"{company_name}??  - Sorry, I am not sure what they do!")
        continue #Skip the rest of the current loop iteration and immediately start the next iteration.

    print(f"--\033[32m{company_name} \033[0m       {about_the_company}--") #added some color as wqell
