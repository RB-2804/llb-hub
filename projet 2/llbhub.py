import sqlite3
from flask import Flask, request, render_template, redirect, flash, url_for
import hashlib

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
app.secret_key = 'MIIJJwIBAAKCAgB3wqPxivYIuCdGKnqGcrk3H1GT8L4OX9TCeiuLBAyhurJNRyXA'

lst_tuple_id_pronote = requete('SELECT id_pronote FROM id_pronote')
id = ''
lst_id_pronote = []
for i in range(len(lst_tuple_id_pronote)):
    lst_id_pronote.append(lst_tuple_id_pronote[i][0])

@app.route('/', methods=['GET', 'POST'])
def index():
    global id
    if request.method == 'POST':
        texte = request.form.get('zoneTexte')
        if texte in lst_id_pronote:
            id = f"SELECT id_eleve FROM id_pronote WHERE id_pronote = '{texte}'"
            return redirect(url_for('login'))
        else:
            flash('Erreur : id n\'est pas dans la liste')
    return render_template('llbhub.html')

@app.route('/login')
def login():
    return "login"

if __name__ == '__main__':
    app.run(debug=True)

