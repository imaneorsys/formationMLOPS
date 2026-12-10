import pandas as pd
import joblib
from sklearn.linear_model import LogisticRegression

# 1. Lire les données
data = pd.read_csv('data/customer_churn.csv')

# 2. Séparer les informations clients et la cible à prédire
X = data[['Age', 'Account_Manager', 'Years', 'Num_Sites']]   
y = data['Churn']

# 3. Entraîner une régression logistique
model = LogisticRegression()
model.fit(X, y)

# 4. Sauvegarder le modèle
joblib.dump(model, 'model/churn.pkl')

print('Modèle sauvegardé dans model/churn.pkl')
