import tkinter as tk
import webbrowser
import dati
from PIL import Image, ImageTk
import tkinter.font as tkfont

def avvia_app():
    finestra = tk.Tk()
    finestra.title("MuscleVision")
    finestra.geometry("1100x800")
    finestra.configure(bg="#1e1e2e")

    default_font = tkfont.nametofont("TkDefaultFont")
    default_font.configure(size=13)

    vista_attuale = "fronte"
    img_fronte_tk = None
    img_retro_tk = None

    #PANNELLO SINISTRO
    pannello_sinistro = tk.Frame(finestra, bg="#1e1e2e", width=450)
    pannello_sinistro.pack(side="left", fill="y", padx=10, pady=10)
    pannello_sinistro.pack_propagate(False)

    tk.Label(pannello_sinistro, text="Atlante", bg="#1e1e2e", fg="white", font=tkfont.Font(size=20, weight="bold")).pack(pady=10)

    canvas = tk.Canvas(pannello_sinistro, bg="#1e1e2e", highlightthickness=0)
    canvas.pack(fill="both", expand=True, padx=(75, 0))

    #PANNELLO DESTRO
    pannello_destro = tk.Frame(finestra, bg="#282a36")
    pannello_destro.pack(side="right", fill="both", expand=True, padx=10, pady=10)

    card_info = tk.Frame(pannello_destro, bg="#1e1e2e", padx=20, pady=20)
    card_info.pack(fill="x", pady=(0, 20))

    label_titolo = tk.Label(card_info, text="Seleziona un muscolo", bg="#1e1e2e", fg="white", font=tkfont.Font(size=28, weight="bold"))
    label_titolo.pack(pady=(0, 10))

    label_funzione = tk.Label(card_info, text="Passa il mouse sul corpo e clicca su un gruppo muscolare.", bg="#1e1e2e", fg="#a6accd", wraplength=600, justify="center", font=tkfont.Font(size=14))
    label_funzione.pack()

    frame_esercizi = tk.Frame(pannello_destro, bg="#282a36")
    frame_esercizi.pack(fill="both", expand=True)

    label_feedback = tk.Label(pannello_destro, text="", bg="#282a36", fg="white", font=tkfont.Font(size=13, weight="bold"))
    label_feedback.pack(pady=(0, 10))

    def carica_immagine(percorso, larghezza, altezza):
        #Caricamento immagine
        img = Image.open(percorso)
        img = img.resize((larghezza, altezza), Image.Resampling.LANCZOS)
        return ImageTk.PhotoImage(img)

    #CREAZIONE POLIGONI MUSCOLI
    def disegna_zone(vista):
        canvas.delete("all")
        if vista == "fronte":
            canvas.create_image(0, 0, anchor="nw", image=img_fronte_tk)
            canvas.create_polygon([128, 157, 154, 163, 159, 188, 158, 208, 148, 214, 131, 218, 115, 203, 108, 189, 127, 159], fill="", outline="", tags="pettorali")
            canvas.create_polygon([164, 209, 176, 215, 189, 218, 193, 218, 200, 211, 211, 199, 216, 189, 210, 174, 203, 163, 195, 155, 180, 155, 169, 160, 165, 167, 164, 187, 164, 198, 165, 206], fill="", outline="", tags="pettorali")
            canvas.create_polygon([85, 198, 102, 186, 122, 152, 104, 152, 90, 163, 85, 178, 85, 195], fill="", outline="", tags="spalle")
            canvas.create_polygon([201, 154, 223, 186, 239, 198, 238, 179, 234, 166, 226, 155, 221, 152, 210, 150, 201, 153], fill="", outline="", tags="spalle")
            canvas.create_polygon([87, 205, 79, 229, 84, 264, 99, 240, 106, 221, 104, 202, 102, 191, 88, 202], fill="", outline="", tags="bicipiti")
            canvas.create_polygon([222, 192, 220, 214, 224, 232, 230, 249, 241, 264, 246, 250, 246, 235, 244, 220, 239, 208, 222, 192], fill="", outline="", tags="bicipiti")
            canvas.create_polygon([75, 252, 63, 277, 63, 305, 55, 332, 68, 337, 83, 304, 89, 288, 92, 263, 82, 270, 77, 253], fill="", outline="", tags="avambracci")
            canvas.create_polygon([229, 262, 237, 288, 246, 308, 256, 333, 270, 332, 261, 308, 262, 281, 249, 253, 245, 275, 230, 262], fill="", outline="", tags="avambracci")
            canvas.create_polygon([108, 202, 120, 252, 118, 293, 144, 313, 162, 321, 181, 314, 206, 297, 203, 255, 213, 226, 214, 207, 199, 222, 188, 225, 165, 218, 136, 223, 109, 204], fill="", outline="", tags="addominali")
            canvas.create_polygon([114, 332, 107, 357, 105, 387, 108, 417, 116, 443, 129, 455, 139, 448, 149, 420, 155, 395, 156, 379, 155, 369, 122, 334], fill="", outline="", tags="quadricipiti")
            canvas.create_polygon([172, 368, 195, 345, 210, 332, 220, 371, 218, 408, 210, 440, 198, 455, 187, 452, 180, 431, 169, 406, 169, 371], fill="", outline="", tags="quadricipiti")
            canvas.create_polygon([110, 472, 106, 500, 111, 532, 117, 578, 131, 580, 130, 555, 140, 521, 139, 479, 112, 474], fill="", outline="", tags="polpacci")
            canvas.create_polygon([210, 473, 218, 503, 213, 543, 210, 583, 191, 583, 190, 542, 181, 522, 187, 477, 205, 474], fill="", outline="", tags="polpacci")
        else:
            canvas.create_image(0, 0, anchor="nw", image=img_retro_tk)
            canvas.create_polygon([88, 148, 111, 161, 141, 230, 172, 164, 181, 156, 192, 148, 164, 134, 160, 101, 126, 100, 120, 128, 97, 146], fill="", outline="", tags="trapezio")
            canvas.create_polygon([101, 161, 75, 189, 95, 249, 91, 295, 108, 288, 134, 297, 146, 299, 167, 288, 194, 297, 185, 259, 206, 194, 182, 163, 146, 234, 138, 233, 119, 200, 112, 172, 103, 162], fill="", outline="", tags="dorsali")
            canvas.create_polygon([210, 193, 205, 214, 215, 248, 234, 267, 238, 248, 232, 206, 215, 195], fill="", outline="", tags="tricipiti")
            canvas.create_polygon([75, 193, 76, 234, 65, 257, 50, 264, 42, 243, 51, 203, 72, 195], fill="", outline="", tags="tricipiti")
            canvas.create_polygon([220, 260, 233, 267, 238, 252, 254, 275, 262, 332, 251, 337, 229, 296, 220, 264], fill="", outline="", tags="avambracci")
            canvas.create_polygon([64, 260, 62, 288, 35, 337, 18, 333, 28, 273, 42, 249, 50, 258, 60, 259], fill="", outline="", tags="avambracci")
            canvas.create_polygon([90, 299, 104, 296, 111, 295, 125, 299, 137, 305, 138, 334, 140, 348, 136, 361, 119, 369, 105, 369, 86, 364, 79, 350, 81, 329, 85, 309, 90, 299], fill="", outline="", tags="glutei")
            canvas.create_polygon([147, 307, 158, 298, 168, 295, 182, 297, 189, 302, 195, 311, 199, 334, 198, 354, 191, 360, 180, 367, 163, 368, 147, 361, 146, 354, 145, 332, 145, 315, 146, 308], fill="", outline="", tags="glutei")
            canvas.create_polygon([78, 358, 77, 386, 82, 419, 85, 431, 85, 449, 84, 459, 94, 454, 105, 456, 111, 465, 117, 437, 119, 427, 125, 411, 126, 385, 127, 369, 114, 370, 96, 372, 87, 367, 80, 360], fill="", outline="", tags="femorali")
            canvas.create_polygon([152, 368, 167, 373, 181, 373, 192, 373, 201, 356, 203, 386, 203, 405, 196, 433, 195, 445, 197, 462, 180, 452, 175, 455, 173, 464, 164, 448, 163, 432, 156, 417, 150, 395, 150, 381, 151, 370], fill="", outline="", tags="femorali")
            canvas.create_polygon([87, 461, 96, 459, 106, 471, 115, 486, 114, 509, 108, 527, 103, 545, 103, 576, 104, 587, 92, 585, 87, 561, 81, 537, 77, 520, 75, 505, 80, 484, 86, 468], fill="", outline="", tags="polpacci")
            canvas.create_polygon([172, 468, 179, 458, 192, 461, 200, 472, 203, 490, 206, 502, 203, 527, 197, 542, 194, 554, 190, 575, 191, 584, 182, 586, 179, 585, 177, 569, 175, 541, 170, 526, 165, 515, 165, 502, 168, 483, 170, 469], fill="", outline="", tags="polpacci")
            canvas.create_polygon([54, 196, 54, 184, 60, 169, 66, 158, 74, 151, 83, 150, 95, 157, 92, 164, 86, 176, 77, 187, 63, 192], fill="", outline="", tags="spalle")
            canvas.create_polygon([186, 160, 201, 180, 218, 192, 233, 199, 227, 165, 211, 151, 200, 151, 184, 156], fill="", outline="", tags="spalle")


    def gira_vista():
        nonlocal vista_attuale
        if vista_attuale == "fronte":
            vista_attuale = "retro"
            btn_gira.config(text="Gira (retro/fronte)")
        else:
            vista_attuale = "fronte"
            btn_gira.config(text="Gira (fronte/retro)")
        disegna_zone(vista_attuale)

    def aggiungi_alla_scheda(id_muscolo, esercizio, spin_set, spin_rep):
        try:
            n_set = int(spin_set.get())
            n_rep = int(spin_rep.get())
        except ValueError:
            label_feedback.config(text="Errore: inserisci numeri validi", fg="#ff5555")
            return
        nuovo = dati.aggiungi_esercizio(id_muscolo, esercizio["nome"], n_set, n_rep)
        if nuovo:
            label_feedback.config(text=f"{esercizio['nome']} aggiunto: {n_set}x{n_rep}", fg="#50fa7b")
        else:
            label_feedback.config(text=f"{esercizio['nome']} aggiornato: {n_set}x{n_rep}", fg="#ffb86c")

    def quando_clicchi(event):
        item_id = canvas.find_withtag("current")
        if not item_id:
            return
        tags = canvas.gettags(item_id[0])
        if tags:
            id_muscolo = tags[0]
            tutti_i_muscoli = dati.carica_muscoli()
            muscolo_trovato = None
            for m in tutti_i_muscoli:
                if m["id"] == id_muscolo:
                    muscolo_trovato = m
                    break
            if muscolo_trovato:
                canvas.delete("marker_selezione")
                x, y = event.x, event.y
                canvas.create_oval(x-10, y-10, x+10, y+10, outline="#ffffff", width=3, tags="marker_selezione")
                canvas.create_oval(x-4, y-4, x+4, y+4, fill="#ffffff", outline="", tags="marker_selezione")

                label_titolo.config(text=muscolo_trovato["nome"])
                label_funzione.config(text=muscolo_trovato["funzione"])
                label_feedback.config(text="")

                for widget in frame_esercizi.winfo_children():
                    widget.destroy()

                for es in muscolo_trovato["esercizi"]:
                    riga = tk.Frame(frame_esercizi, bg="#1e1e2e", padx=15, pady=15)
                    riga.pack(fill="x", pady=5)

                    tk.Label(riga, text=es["nome"], bg="#1e1e2e", fg="#ffb86c", font=tkfont.Font(size=16, weight="bold"), anchor="w").pack(fill="x")
                    tk.Label(riga, text=es["descrizione"], bg="#1e1e2e", fg="white", wraplength=600, justify="left", anchor="w", font=tkfont.Font(size=13)).pack(fill="x", pady=5)

                    btn_video = tk.Button(riga, text="Guarda video", bg="#6272a4", fg="white", font=tkfont.Font(size=11, weight="bold"), padx=10, pady=5, relief="flat", cursor="hand2", command=lambda url=es["video_url"]: webbrowser.open(url))
                    btn_video.pack(anchor="w", pady=(5, 0))

                    controlli = tk.Frame(riga, bg="#1e1e2e")
                    controlli.pack(anchor="w", pady=(10, 0))

                    tk.Label(controlli, text="Set:", bg="#1e1e2e", fg="white").pack(side="left")
                    spin_set = tk.Spinbox(controlli, from_=1, to=10, width=3, state="readonly")
                    spin_set.pack(side="left", padx=(5, 15))

                    tk.Label(controlli, text="Rep:", bg="#1e1e2e", fg="white").pack(side="left")
                    spin_rep = tk.Spinbox(controlli, from_=1, to=50, width=3, state="readonly")
                    spin_rep.pack(side="left", padx=(5, 15))

                    tk.Button(controlli, text="Aggiungi", bg="#50fa7b", fg="#1e1e2e", relief="flat", cursor="hand2", padx=4, pady=1, font=tkfont.Font(size=9), command=lambda m=muscolo_trovato["id"], e=es, s=spin_set, r=spin_rep: aggiungi_alla_scheda(m, e, s, r)).pack(side="left")

    def mostra_scheda():
        for widget in frame_esercizi.winfo_children():
            widget.destroy()
        label_titolo.config(text="La mia scheda")
        label_funzione.config(text="Esercizi Aggiunti")
        label_feedback.config(text="")
        canvas.delete("marker_selezione")

        scheda = dati.carica_scheda()
        if not scheda:
            tk.Label(frame_esercizi, text="La scheda è vuota!", bg="#282a36", fg="#a6accd", font=tkfont.Font(size=14)).pack(pady=20)
        else:
            for voce in scheda:
                riga = tk.Frame(frame_esercizi, bg="#1e1e2e", padx=15, pady=15)
                riga.pack(fill="x", pady=5)
                tk.Label(riga, text=voce["esercizio"], bg="#1e1e2e", fg="#ffb86c", font=tkfont.Font(size=16, weight="bold"), anchor="w").pack(fill="x")
                tk.Label(riga, text=f"{voce['set']} serie x {voce['rep']} ripetizioni", bg="#1e1e2e", fg="white", font=tkfont.Font(size=13), anchor="w").pack(fill="x", pady=5)

        btn_torna = tk.Button(frame_esercizi, text="Torna all'atlante", bg="#44475a", fg="white", font=tkfont.Font(size=12, weight="bold"), padx=10, pady=5, relief="flat", cursor="hand2", command=ripristina_vista)
        btn_torna.pack(pady=20)

    def ripristina_vista():
        label_titolo.config(text="Seleziona un muscolo")
        label_funzione.config(text="Passa il mouse sul corpo e clicca su un gruppo muscolare.")
        for widget in frame_esercizi.winfo_children():
            widget.destroy()

    #CREAZIONE PULSANTI
    btn_gira = tk.Button(pannello_sinistro, text="Gira (fronte/retro)", command=gira_vista, bg="#44475a", fg="white", padx=10, pady=5, relief="flat", cursor="hand2", font=tkfont.Font(size=12))
    btn_gira.pack(pady=10)

    btn_scheda = tk.Button(pannello_sinistro, text="La mia scheda", command=mostra_scheda, bg="#50fa7b", fg="#1e1e2e", padx=10, pady=5, relief="flat", cursor="hand2", font=tkfont.Font(size=12, weight="bold"))
    btn_scheda.pack(pady=5)

    #CARICAMENTO IMMAGINI
    try:
        img_fronte_tk = carica_immagine("immagini/fronte.png", 300, 650)
        img_retro_tk = carica_immagine("immagini/retro.png", 300, 650)
        disegna_zone(vista_attuale)
    except Exception as e:
        canvas.create_text(150, 200, text="Errore nel caricamento immagini!", fill="white")
        print("Errore dettagliato:", e)

    canvas.bind("<Button-1>", quando_clicchi)
    finestra.mainloop()
if __name__ == "__main__":
    avvia_app()