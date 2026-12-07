
# auth.py

USERNAME = "kendy"
PASSWORD = "Intense@2026"

# Fonction de vérification
def verifier_identifiants(username, password):

    if username == USERNAME and password == PASSWORD:
        return True

    return False
