import tkinter as tk
import pandas as pd
from game import VARIABLES, TARGET, compare, read_propositions, train_ai

modele, test = train_ai("amil/cars_europe.csv")
echantillon = test.sample(5).reset_index(drop=True)
etape = 0
score_joueur = 0
score_ia = 0

fenetre = tk.Tk()
fenetre.title("La Juste Conso contre l'IA")
fenetre.geometry("420x260")

label_voiture = tk.Label(fenetre, text="", font=("Arial", 11, "bold"))
label_voiture.pack(pady=10)

entry_prop = tk.Entry(fenetre)
entry_prop.pack(pady=5)

label_resultat = tk.Label(fenetre, text="")
label_resultat.pack(pady=10)

label_score = tk.Label(fenetre, text="Score : Vous 0 - 0 IA")
label_score.pack(pady=5)


def afficher_voiture():
  if etape < len(echantillon):
    car = echantillon.iloc[etape]
    texte = (
        "Manche "
        + str(etape + 1)
        + " : "
        + str(car["name"])
        + " ("
        + str(car["year"])
        + ")\n"
        + str(car["weight"])
        + " kg | "
        + str(car["horsepower"])
        + " ch | "
        + str(car["cylinders"])
        + " cm3"
    )
    label_voiture.config(text=texte)
  else:
    label_voiture.config(text="Partie terminée !")
    btn_valider.config(state="disabled")


def valider():
  global etape, score_joueur, score_ia
  prop = read_propositions(entry_prop.get())
  if prop is None:
    label_resultat.config(text="Entrez un nombre positif valide !")
    return

  car = echantillon.iloc[etape]
  car_df = pd.DataFrame([car[VARIABLES]])
  pred_ia = round(float(modele.predict(car_df)[0]), 1)
  reelle = float(car[TARGET])

  gagnant = compare(prop, pred_ia, reelle)
  if gagnant == "player":
    score_joueur += 1
  elif gagnant == "ai":
    score_ia += 1

  label_resultat.config(
      text="Réel : "
      + str(reelle)
      + " | Vous : "
      + str(prop)
      + " | IA : "
      + str(pred_ia)
      + " -> "
      + gagnant
  )
  label_score.config(
      text="Score : Vous " + str(score_joueur) + " - " + str(score_ia) + " IA"
  )
  entry_prop.delete(0, tk.END)
  etape += 1
  afficher_voiture()


btn_valider = tk.Button(fenetre, text="Valider mon estimation", command=valider)
btn_valider.pack(pady=5)

afficher_voiture()
fenetre.mainloop()