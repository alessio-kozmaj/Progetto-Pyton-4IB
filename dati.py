import json

FILE_MUSCOLI = "data/muscoli.json"
FILE_SCHEDA = "data/scheda.json"

def carica_muscoli():
    """Legge il file JSON dei muscoli e restituisce la lista."""
    try:
        with open(FILE_MUSCOLI, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        print("ERRORE: File muscoli.json non trovato.")
        return []
    except json.JSONDecodeError:
        print("ERRORE: Il file muscoli.json è scritto male.")
        return []

def carica_scheda():
    """Legge la scheda salvata. Se il file non esiste, restituisce una lista vuota."""
    try:
        with open(FILE_SCHEDA, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("ERRORE: La scheda è scritta male.")
        return []

def salva_scheda(scheda):
    """Scrive la lista della scheda sul file JSON."""
    with open(FILE_SCHEDA, "w", encoding="utf-8") as file:
        json.dump(scheda, file, indent=4, ensure_ascii=False)

def aggiungi_esercizio(id_muscolo, nome_esercizio, n_set, n_rep):
    """Aggiunge un esercizio alla scheda. Se esiste già, aggiorna i valori."""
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