import pandas as pd 
from sklearn.linear_model import LinearRegression 
from sklearn.model_selection import train_test_split   

VARIABLES = ["weight", "horsepower", "displacement"] 
TARGET = "l_per_100km"


def train_ai(path='dataset/converted_cars.csv'):
    cars = pd.read_csv(path)
    
    X = cars[VARIABLES]
    y = cars[TARGET]
    
    X_train, X_test, y_train, y_test = train_test_split(     
        X, y, test_size=0.2, random_state=42)
    
    modele = LinearRegression(  )
    modele.fit(X_train, y_train)   
    
    return modele, cars.loc[X_test.index]
    

def read_propositions(text):
    try:
        value = float(text.replace(",", "."))
        return value if value > 0 else None
    except ValueError:
        return None
        

def compare(proposition_player, proposition_ai, real_value):
    ecart_j = abs(proposition_player - real_value)
    ecart_a = abs(proposition_ai - real_value)
    retour = ''
    if ecart_j < ecart_a:
        retour = 'player'
    elif ecart_a == ecart_j:
        retour = 'draw'
    else:
        retour = 'ai'
    return retour


def play_game(modele, test, nb_rounds=5):
    score_player = 0
    score_ai = 0
    erreur_humain = []
    erreur_ia = []
    cars = test.sample(nb_rounds)

    numero = 1
    for _, car in cars.iterrows():
        print('')
        print('Manche', numero, ':', car['car_name'], '(' + str(car['model_year']) + ')', '-', round(car['weight']), 'kg,', car['horsepower'], 'ch,', round(car['displacement'] * 16.387), 'cm3')
        reponse = read_propositions(input('Votre estimation (L/100 km) : '))
        while reponse == None:
            print('Mauvaise réponse, il faut un nombre positif')
            reponse = read_propositions(input('Votre estimation (L/100 km) : '))

        prediction_ia = round(modele.predict(pd.DataFrame([car[VARIABLES]]))[0], 1)
        vraie_conso = car[TARGET]

        gagnant = compare(reponse, prediction_ia, vraie_conso)
        if gagnant == 'player':
            score_player += 1
            texte = 'vous'
        elif gagnant == 'ai':
            score_ai += 1
            texte = 'ia'
        else:
            texte = 'egalite'

        erreur_humain.append(abs(reponse - vraie_conso))
        erreur_ia.append(abs(prediction_ia - vraie_conso))

        print('  Vraie conso :', vraie_conso, '| Vous :', reponse, '| IA :', prediction_ia, '-> gagnant :', texte)
        print('  Score : vous', score_player, '-', score_ai, 'IA')
        numero += 1

    print('')
    print('Partie terminée !')
    print('Votre erreur moyenne :', round(sum(erreur_humain) / len(erreur_humain), 2), 'L/100 km')
    print("Erreur moyenne de l'IA :", round(sum(erreur_ia) / len(erreur_ia), 2), 'L/100 km')


if __name__ == "__main__":
    modele, test = train_ai()
    play_game(modele, test)
