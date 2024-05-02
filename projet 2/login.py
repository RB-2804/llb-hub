import hashlib
from flask import Flask, request, render_template
import sqlite3

def requete_insert(r,v):
    """
    E : r est de type str / la requete a éxécuter
    S : reponse est une liste de tuple / le résultat de la requete
    """
    connexion = sqlite3.connect("BDD_Course.db")
    curseur = connexion.cursor()

    curseur.execute(r,v)

    connexion.commit()
    curseur.close()
    connexion.close()

def requete(r):
    """
    E : r est de type str / la requete a éxécuter
    S : reponse est une liste de tuple / le résultat de la requete
    """
    connexion = sqlite3.connect("BDD.db")
    curseur = connexion.cursor()

    curseur.execute(r)

    reponse = curseur.fetchall()
    connexion.close()

    return reponse

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('login.html')

@app.route('/inscription', methods=['POST'])
def inscription():
    nom = request.form['nom']
    prenom = request.form['prenom']
    email = request.form['email']
    m = hashlib.sha256(request.form['motdepasse'].encode()).hexdigest()
    classe = 'Tle1' #retirer la classe ajouter dans id_pronote

    print(f'Nom: {nom}')
    print(f'Prénom: {prenom}')
    print(f'Classe: {classe}')
    print(f'Email: {email}')
    print(f'MDP: {m}')

    requete_insert("INSERT INTO eleves VALUES (?,?,?,?,?);", (id[0][0], nom, prenom, classe, email))

    return render_template('mess.html')


if __name__ == '__main__':
    app.run(debug=True)