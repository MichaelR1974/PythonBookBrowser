#Benutzerlogging
# Ausgabe welche Bücher (Autor und Titel) zur Verfügung stehen
# - Auswahl ob alle Bücher durchsucht werden sollen oder ein spezifisches
# - Mögliche Ausgaben (entweder für ein spezifisches Buch oder insgesamt und jeweils pro
# Buch):
# o Wie häufig kommt ein pattern vor
# o Anzahl von Leerzeichen
# o Anzahl von Wörtern
# o Anzahl von Zeilen




import re

class UserLoggin:
    def __init__(self, username, password):
       
        self.username = username
        self.password = password
         
        if self.password == "1234" and self.username == "admin":
          print("Login successful")
          print("Welcome in your BookBrowser!!!")
          Books().book_browser()
          
        else:
          print("Login failed")
        
        
class Books:
    def __init__(self):
        self.books = {
            1: ("Shakespeare", "A Midsummer Night's Dream", "a_midsummer_nights_dream.txt"),
            2: ("Charles Dickens", "A Tale of Two Cities", "a_tale_of_two_cities.txt"),
            3: ("Unbekannt", "Beowulf", "beowulf.txt"),
            4: ("Mary Shelley", "Frankenstein", "frankenstein_or_the_modern_prometheus.txt"),
            5: ("Oscar Wilde", "The Picture of Dorian Gray", "picture_of_dorian_gray.txt"),
            6: ("Arthur Conan Doyle", "The Adventures of Sherlock Holmes", "the_adventures_of_sherlock_holmes.txt"),
            7: ("F. Scott Fitzgerald", "The Great Gatsby", "the_great_getsby.txt"),
            8: ("H. G. Wells", "The War of the Worlds", "the_war_of_the_worlds.txt"),
            9: ("Lewis Carroll", "Alice in Wonderland", "alice_in_wonderland.txt"),
            0: ("Alle Autoren", "Alle Bücher", None)
        }
        
    
        
    def book_browser(self):
        print("Please select the number of the book you want to read")
       
        for nummer, (autor,titel, _) in self.books.items():
            print(f"{nummer}: {autor} - {titel}")
        selection = int(input("Please select 1 - 10 or 0 for all books: "))
        BookSelection(self.books).book_selection(selection)



class BookSelection:
        def __init__(self,books):
            self.books = books

        def book_selection(self,selection):
            if selection == 0 :
                 for nummer, (autor, titel, datei) in self.books.items():
                     if nummer != 0:  # skip the "Alle werden ausgesucht" entry
                        print(f"{nummer}: {autor} -{titel}")
                        Pattern().analyze_book(datei)

            elif selection in self.books:
                autor, titel, datei = self.books[selection]
                print(f"You selected: {titel}")
                Pattern().analyze_book(datei)

            else:
                 print("Invalid selection")





class Pattern:
    def analyze_book(self, filename):
        if not filename:
            return
        try:
            with open(filename, "r", encoding="utf-8") as file:
                text = file.read()

            
            print("Anzahl Leerzeichen:", text.count(" "))
            print("Anzahl Wörter:", len(text.split()))
            print("Anzahl Zeilen:", text.count("\n") + 1 if text else 0)

            # Pattern-Suche
            pattern = r"Zauber"  
            matches = len(re.findall(pattern, text, flags=re.IGNORECASE))
            print(f"Pattern '{pattern}' kommt {matches} mal vor.")

        except FileNotFoundError:
            print(f"Datei {filename} nicht gefunden.")

    
# Main program
username = input("Please enter your username: ")
password = input("Please enter your password: ")

UserLoggin(username, password)
 
