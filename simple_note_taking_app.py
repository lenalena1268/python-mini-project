#create a small program to save and view notes using text files
file = open("mynote.text","w")
file.write("Hwllo")
file.close

def write_note():
    note = input("write your note:")
    with open("mynote.txt","a") as file:
     file.write(note + "\n")
     print("Note saved Successfully!")

def read_note():
   try:
      with open("mynote.txt","r") as file:
         notes = file.readlines()
         if not notes:
            print("No notes found.")
         else:
            print("\n..........Your Notes.........  ")
            for line in notes:
               print(line.strip())
   except FileNotFoundError:
      print("No note file found yt,write a note first!")

def  main():
   while True:
      print("1. Write a new note")
      print("2. View all  notes")
      print("3.Exit")
      choice = input("Enter your choice:")

      if choice == "1":
         write_note()
      elif choice == "2":
         read_note()
      elif choice == "3":
         print("Good bye..")
         break
      else:
         print("Invalid choice try agian.")

main()

      
    
