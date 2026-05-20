"""
dictionary management
"""
dictionary={
"python":"programming",
"java":"programming",
"dbms":"database management system",
"c":"language"
}
print("****************************************")
print(f"this is dictionary {dictionary}")
while True:
    print("****************************************")
    print("Dictionary management System:")
    print("****************************************")
    print("1.ADD WORDS")
    print("2.SEARCH FOR MEANING")
    print("3.DISPLAY ALL WORDS")
    print("4..UPDATE MEANING")
    print("5.DELETE THE WORD")
    print("6.DISPLAY THE DICTIONARY")
    print("7.EXIT")
    print("****************************************")
    choice=int(input("ENTER YOUR CHOICE: "))
    if choice==1:
        word=input("enter the word:").lower()
        meaning=input("enter the meaning:")
        dictionary[word]=meaning
        print("*word added sucessfully*")
    elif choice==2:
        element=input("enter the word for search for meaning:").lower()
        a=dictionary.get(element)
        print(f"meaning of the word : {a}")
    elif choice==3:
        print("the words of the dictionary:",dictionary.keys())
    elif choice==4:
        word=input("enter the word for changing meaning:")
        meaning=input("enter the updated meaning:")
        dictionary[word]=meaning
        print("*meaning updated*")
    elif choice==5:
        delete=input("enter word to delete:")
        b=dictionary.pop(delete)
        print("*deleted sucessfully*")
    elif choice==6:
        print(dictionary)
    elif choice==7:
        print("****************************************")
        print("*****************EXITED*****************")
        print("****************************************")
        break

    
