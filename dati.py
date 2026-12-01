import json

def carica_muscoli():
    """Legge il file JSON e restituisce la lista dei muscoli."""
    try:
        with open("data/muscoli.json", "r", encoding="utf-8") as file:
            # json.load trasforma il testo in liste e dizionari Python
            muscoli = json.load(file)
            return muscoli
            
    except FileNotFoundError:
        print("ERRORE: Impossibile trovare il file 'data/muscoli.json'")
        return []
        
    except json.JSONDecodeError:
        print("ERRORE: Il file JSON contiene un errore di sintassi.")
        return []

FILE_SCHEDA = "data/scheda.json"

def carica_scheda():  # serve a caricare nella scheda l'esercizio
    try:
        with open(FILE_SCHEDA, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("ERRORE: scheda.json contiene un errore di sintassi.")
        return []

def salva_scheda(scheda):
    with open(FILE_SCHEDA, "w", encoding="utf-8") as file:
        json.dump(scheda, file, indent=4, ensure_ascii=False)

def aggiungi_esercizio(id_muscolo, nome_esercizio, n_set, n_rep):
    scheda = carica_scheda()

    for voce in scheda:
        if voce["esercizio"] == nome_esercizio:
            voce["set"] = n_set
            voce["rep"] = n_rep
            salva_scheda(scheda)
            return False

    scheda.append({
        "muscolo": id_muscolo,
        "esercizio": nome_esercizio,
        "set": n_set,
        "rep": n_rep
    })
    salva_scheda(scheda)
    return True
