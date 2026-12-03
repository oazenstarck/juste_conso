import pandas as pd 
from sklearn.linear_model import LinearRegression 
from sklearn.model_selection import train_test_split   

VARIABLES = ["weight", "horsepower", "cylinders"] 
TARGET = "conso_l100km"


def train_ai(path='../dataset/converted_cars.csv'):
    cars = pd.read_csv(path)
    weight = (cars["weight"] / 1000).tolist()
    conso = cars["l_per_100km"].tolist()
    
    modele = LinearRegression()
    VARIABLES = ["weight", "horsepower", "cylinders"]
    X = cars[VARIABLES]
    y = cars["l_per_100km"]
    X_train, X_test, y_train, y_test = train_test_split(     
        X, y, test_size=0.2, random_state=42)
    modele.fit(X_train, y_train)   
    return (modele, cars.loc[X_test.index])
    

def read_propositions(text):
    pass


def compare(proposition_player, proposition_ai, real_value):
    pass


def play_game(modele, test, nb_rounds=5):
    score_player = 0
    score_ai = 0
    erreur_humain = []
    erreur_ia = []

    cars = test.sample(nb_rounds)

train_ai()