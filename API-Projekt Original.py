import tkinter as tk #Grafische Oberfläche für später
import requests

#Das Programm zum Testen zuerst mit der Ausgabenzeile programmiert
print("Test der Büchersuche mit Terminal.\n")
Buchsuche=input("Nach welchem Buch möchtest du suchen?: ")

#Formatiert die Leerzeichen der Eingabe in "+"
Formatiert=Buchsuche.replace(" ", "+")

URL=f"https://openlibrary.org/search.json?q={Formatiert}"

print("\nSuche läuft...")
Antwort=requests.get(URL)

if (Antwort.status_code==200): #Aus dem Internet, Status 200 bedeutet "Zustand OK"
    Daten=Antwort.json() #Von JSON in eine Dictionary
    
    #Docs ist die Liste der gefundenen Ergebnisse, leere Liste falls keine 
    Bücherliste=Daten.get("docs", [])
    Anzahl=Daten.get("numFound", 0)
    
    if Anzahl>0:
        print(f"\nEs wurden insgesamt {Anzahl} Bücher gefunden.")
        print("Hier sind die ersten 10 Ergebnisse:\n")
        print("-"*40)

        Zähler=0
        for Buch in Bücherliste:
            if Zähler>=10: #10 Bücher maximal
                break
            
            #Auch Fallbacks, sodass kein Absturz entsteht
            Titel=Buch.get("title", "Unbekannter Titel")
            
            Autoren=Buch.get("author_name", ["Unbekannter Autor"])
            ErsterAutor=Autoren[0] #Vereinfacht nur den ersten Autor
            
            Jahr=Buch.get("first_publish_year", "Unbekannt")
            
            print(f"Titel: {Titel}")
            print(f"Autor: {ErsterAutor}")
            print(f"Erscheinungsjahr: {Jahr}")
            print("-" * 40)
            
            Zähler+=1
        
    else:
        print("Es wurden leider keine Bücher für diesen Suchbegriff gefunden.")
        
else:
    print(f"Fehler bei der Abfrage! Fehler: {Antwort.status_code}")