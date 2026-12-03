from pathlib import Path
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

BASE_DIR = Path(__file__).resolve().parent
VARIABLES = ["weight", "horsepower", "cylinders"]
TARGET = "conso_1100km"


def train_ai(path=BASE_DIR / "cars_europe.csv"):
  cars = pd.read_csv(path)

  if "name" not in cars.columns and "car_name" in cars.columns:
    cars["name"] = cars["car_name"]
  if "year" not in cars.columns and "model_year" in cars.columns:
    cars["year"] = cars["model_year"]
  if "weight_kg" in cars.columns:
    cars["weight"] = cars["weight_kg"]
  if "horsepower_ch" in cars.columns:
    cars["horsepower"] = cars["horsepower_ch"]
  if "cylinders_cm3" in cars.columns:
    cars["cylinders"] = cars["cylinders_cm3"]

  X = cars[VARIABLES]
  y = cars[TARGET]
  X_train, X_test, y_train, y_test = train_test_split(
      X, y, test_size=0.2, random_state=42
  )
  modele = LinearRegression()
  modele.fit(X_train, y_train)
  test = cars.loc[X_test.index]
  return (modele, test)


def read_propositions(text):
  text = text.replace(",", ".")
  try:
    valeur = float(text)
    if valeur > 0:
      return valeur
    return None
  except ValueError:
    return None


def compare(proposition_player, proposition_ai, real_value):
  ecart_player = abs(proposition_player - real_value)
  ecart_ai = abs(proposition_ai - real_value)
  if ecart_player < ecart_ai:
    return "player"
  elif ecart_ai < ecart_player:
    return "ai"
  else:
    return "draw"


def save_score(score_player, score_ai, moyenne_player, moyenne_ai):
  caminho_scores = BASE_DIR / "scores.txt"
  with open(caminho_scores, "a", encoding="utf-8") as f:
    linha = (
        "Score: Joueur "
        + str(score_player)
        + " - "
        + str(score_ai)
        + " IA | Erreur moyenne: "
        + str(round(moyenne_player, 2))
        + " vs "
        + str(round(moyenne_ai, 2))
        + " L/100 km\n"
    )
    f.write(linha)


def play_game(modele, test, nb_rounds=5):
  cars = test.sample(nb_rounds)
  score_player = 0
  score_ai = 0
  erreurs_player = []
  erreurs_ai = []
  manche = 1

  for index, car in cars.iterrows():
    print(
        "Manche",
        manche,
        ":",
        car["name"],
        "(" + str(car["year"]) + ")",
    )
    print(
        car["weight"],
        "kg,",
        car["horsepower"],
        "ch,",
        car["cylinders"],
        "cm3",
    )

    proposition = None
    while proposition is None:
      saisie = input("Votre estimation (L/100 km) : ")
      proposition = read_propositions(saisie)

    car_df = pd.DataFrame([car[VARIABLES]])
    pred_ai = round(float(modele.predict(car_df)[0]), 1)
    vraie_conso = float(car[TARGET])

    gagnant = compare(proposition, pred_ai, vraie_conso)
    if gagnant == "player":
      score_player = score_player + 1
    elif gagnant == "ai":
      score_ai = score_ai + 1

    erreurs_player.append(abs(proposition - vraie_conso))
    erreurs_ai.append(abs(pred_ai - vraie_conso))

    print(
        "Vraie conso:",
        vraie_conso,
        "| Vous:",
        proposition,
        "| IA:",
        pred_ai,
        "-> gagnant:",
        gagnant,
    )
    print("Score: vous", score_player, "-", score_ai, "IA")
    print("")
    manche = manche + 1

  moyenne_player = sum(erreurs_player) / len(erreurs_player)
  moyenne_ai = sum(erreurs_ai) / len(erreurs_ai)

  print("Partie terminée !")
  print("Votre erreur moyenne :", round(moyenne_player, 2), "L/100 km")
  print("Erreur moyenne de l'IA :", round(moyenne_ai, 2), "L/100 km")
  save_score(score_player, score_ai, moyenne_player, moyenne_ai)


if __name__ == "__main__":
  modele, test = train_ai()
  play_game(modele, test)