import tkinter as tk
from tkinter import scrolledtext
import requests


#FUNKTION: Büchersuche
def SucheStarten():
    # Textfeld freischalten und leeren für neue Ergebnisse
    Ausgabefeld.config(state=tk.NORMAL)
    Ausgabefeld.delete("1.0", tk.END)

    # Eingabe aus dem Tkinter-Textfeld holen
    Buchsuche = Eingabefeld.get().strip()

    if not Buchsuche:
        Ausgabefeld.insert(tk.END, "Bitte gib zuerst einen Suchbegriff ein!\n")
        Ausgabefeld.config(state=tk.DISABLED)
        return

    # Formatiert die Leerzeichen der Eingabe in "+"
    Formatiert = Buchsuche.replace(" ", "+")
    URL = f"https://openlibrary.org/search.json?q={Formatiert}"

    Ausgabefeld.insert(tk.END, "Suche läuft...\n\n")
    Ausgabefeld.update()  # Grafische Oberfläche sofort aktualisieren

    try:
        Antwort = requests.get(URL)

        if (Antwort.status_code == 200): # Status 200 bedeutet "Zustand OK"
            Daten = Antwort.json() # Von JSON in ein Dictionary

            # Docs ist die Liste der gefundenen Ergebnisse, leere Liste falls keine
            Bücherliste = Daten.get("docs", []) # Fallback wenn nichts vorhanden ist
            Anzahl = Daten.get("numFound", 0)

            if Anzahl > 0:
                Ausgabefeld.insert(tk.END, f"Es wurden insgesamt {Anzahl} Bücher gefunden.\n")
                Ausgabefeld.insert(tk.END, "Hier sind die ersten 10 Ergebnisse:\n")
                Ausgabefeld.insert(tk.END, "-" * 45 + "\n\n")

                Zähler = 0
                for Buch in Bücherliste:
                    if Zähler >= 10: # 10 Bücher maximal
                        break

                    # Auch Fallbacks, sodass kein Absturz entsteht
                    Titel = Buch.get("title", "Unbekannter Titel")
                    Autoren = Buch.get("author_name", ["Unbekannter Autor"])
                    ErsterAutor = Autoren[0] # Vereinfacht nur den ersten Autor
                    Jahr = Buch.get("first_publish_year", "Unbekannt")

                    Ausgabefeld.insert(tk.END, f"📖 Titel: {Titel}\n")
                    Ausgabefeld.insert(tk.END, f"👤 Autor: {ErsterAutor}\n")
                    Ausgabefeld.insert(tk.END, f"📅 Erscheinungsjahr: {Jahr}\n")
                    Ausgabefeld.insert(tk.END, "-" * 45 + "\n\n")

                    Zähler += 1
            else:
                Ausgabefeld.insert(tk.END, "Es wurden leider keine Bücher für diesen Suchbegriff gefunden.\n")
        else:
            Ausgabefeld.insert(tk.END, f"Fehler bei der Abfrage! Fehler: {Antwort.status_code}\n")

    except requests.exceptions.RequestException as Fehler:
        Ausgabefeld.insert(tk.END, f"Netzwerkfehler: {Fehler}\n")

    # Textfeld schreibgeschützt machen
    Ausgabefeld.config(state=tk.DISABLED)



# GRAFISCHE OBERFLÄCHE von der KI
# 1. Hauptfenster erstellen
Fenster = tk.Tk()
Fenster.title("Büchersuche - Open Library API")
Fenster.geometry("600x550")
Fenster.configure(bg="#f4f6f8")

# Styling-Farben
Hauptfarbe = "#2c3e50"
Knopffarbe = "#3498db"

# 2. Überschrift
Haupttitel = tk.Label(
    Fenster, 
    text="📚 Open Library Büchersuche", 
    font=("Helvetica", 16, "bold"), 
    bg="#f4f6f8", 
    fg=Hauptfarbe
)
Haupttitel.pack(pady=(15, 10))

# 3. Suchbereich (Rahmen für Eingabefeld & Button nebeneinander)
Suchbereich = tk.Frame(Fenster, bg="#f4f6f8")
Suchbereich.pack(fill="x", padx=20, pady=5)

Eingabefeld = tk.Entry(Suchbereich, font=("Helvetica", 12), width=30)
Eingabefeld.pack(side="left", fill="x", expand=True, padx=(0, 10))
Eingabefeld.focus() # Legt den Fokus direkt ins Eingabefeld
Eingabefeld.bind("<Return>", lambda Ereignis: SucheStarten()) # Enter-Taste löst Suche aus

Suchknopf = tk.Button(
    Suchbereich, 
    text="Suchen", 
    font=("Helvetica", 11, "bold"), 
    bg=Knopffarbe, 
    fg="white", 
    activebackground="#2980b9",
    activeforeground="white",
    relief="flat",
    padx=15, 
    pady=3,
    command=SucheStarten
)
Suchknopf.pack(side="right")

# 4. Ausgabebereich (Scrollbares Textfeld)
Ausgabebereich = tk.Frame(Fenster, bg="#f4f6f8")
Ausgabebereich.pack(fill="both", expand=True, padx=20, pady=(15, 20))

Ausgabefeld = scrolledtext.ScrolledText(
    Ausgabebereich, 
    font=("Consolas", 10), 
    wrap=tk.WORD, 
    bg="white", 
    fg="#2c3e50"
)
Ausgabefeld.pack(fill="both", expand=True)

# 5. Hauptschleife starten
Fenster.mainloop()
