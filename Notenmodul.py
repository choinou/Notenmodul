# Notenrechner für Schule
# Gewichtung:
# K1–K3 = 40%, Mündlich = 50%, Referat = 10%

FACHER = ["Mathe", "Deutsch", "Latein"]

GEWICHTE = {
    "Klausuren": 0.40,
    "Muendlich": 0.50,
    "Referat": 0.10
}

def eingabe_note(text):
    while True:
        try:
            note = float(input(text))
            if 1.0 <= note <= 6.0:
                return note
            else:
                print("Bitte eine Note zwischen 1 und 6 eingeben.")
        except ValueError:
            print("Ungültige Eingabe. Bitte Zahl eingeben.")

def berechne_durchschnitt(k1, k2, k3, muendlich, referat):
    klausur_schnitt = (k1 + k2 + k3) / 3
    gesamt = (
        klausur_schnitt * GEWICHTE["Klausuren"] +
        muendlich * GEWICHTE["Muendlich"] +
        referat * GEWICHTE["Referat"]
    )
    return round(gesamt, 2)

def main():
    print("📘 Notenrechner\n")

    ergebnisse = {}

    for fach in FACHER:
        print(f"\n--- {fach} ---")
        k1 = eingabe_note("K1: ")
        k2 = eingabe_note("K2: ")
        k3 = eingabe_note("K3: ")
        muendlich = eingabe_note("Mündliche Mitarbeit: ")
        referat = eingabe_note("Referat: ")

        durchschnitt = berechne_durchschnitt(k1, k2, k3, muendlich, referat)

        ergebnisse[fach] = {
            "K1": k1,
            "K2": k2,
            "K3": k3,
            "Mündlich": muendlich,
            "Referat": referat,
            "Durchschnitt": durchschnitt
        }

    print("\n📊 Ergebnisse:")
    print("-" * 60)
    for fach, daten in ergebnisse.items():
        print(f"{fach}:")
        print(
            f"  K1={daten['K1']} | K2={daten['K2']} | K3={daten['K3']} | "
            f"Mündlich={daten['Mündlich']} | Referat={daten['Referat']} "
            f"=> Ø {daten['Durchschnitt']}"
        )

if __name__ == "__main__":
    main()
