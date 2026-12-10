
from flask import Flask, request, jsonify
import joblib
import pandas as pd
from datetime import datetime

# 1. Création de l'application Flask
app = Flask(__name__)

# 2. Chargement du modèle Random Forest
modele = joblib.load("modele_random_forest.joblib")

# 3. Route d'accueil : vérifier que le serveur fonctionne
@app.route("/", methods=["GET"])
def accueil():
    return jsonify({
        "message": "Serveur de la poubelle intelligente opérationnel"
    })

# 4. Route de prédiction : recevoir les données de l'ESP32
@app.route("/predict", methods=["POST"])
def prediction():

    # Récupération des données envoyées en JSON
    donnees = request.get_json()

    if not donnees:
        return jsonify({"erreur": "Aucune donnée reçue"}), 400

    try:
        # Extraction des quatre variables
        heure = float(donnees["heure"])
        jour_semaine = int(donnees["jour_semaine"])
        niveau = float(donnees["niveau"])
        niveau_prec = float(donnees["niveau_prec"])

        # Vérification des valeurs
        if not 0 <= heure <= 23:
            raise ValueError("L'heure doit être comprise entre 0 et 23")

        if not 0 <= jour_semaine <= 6:
            raise ValueError("Le jour doit être compris entre 0 et 6")

        if not 0 <= niveau <= 100 or not 0 <= niveau_prec <= 100:
            raise ValueError("Les niveaux doivent être compris entre 0 et 100")

        # Préparation des données dans le bon ordre
        entrees = pd.DataFrame([{
            "heure": heure,
            "jour_semaine": jour_semaine,
            "niveau": niveau,
            "niveau_prec": niveau_prec
        }])

        # Prédiction avec Random Forest
        niveau_futur = float(modele.predict(entrees)[0])

        # Limitation du résultat entre 0 et 100 %
        niveau_futur = max(0, min(100, niveau_futur))

        # Réponse envoyée à l'ESP32
        return jsonify({
            "niveau_actuel": niveau,
            "prediction_1h": round(niveau_futur, 2),
            "message": "Prediction effectuee avec succes"
        })

    except (KeyError, TypeError, ValueError) as erreur:
        return jsonify({"erreur": str(erreur)}), 400


# 5. Démarrage local du serveur
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
