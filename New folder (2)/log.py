from flask import Flask, render_template, request, redirect, url_for
import hashlib
import sqlite3

def requete_insert(r, v):
    """
    E : r est de type str / la requete a éxécuter
    S : reponse est une liste de tuple / le résultat de la requete
    """
    connexion = sqlite3.connect("BDD.db")
    curseur = connexion.cursor()

    curseur.execute(r, v)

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

messages_whatsapp = [
    {"content": "Salut, comment ça va ?", "sender": "user"},
    {"content": "Ça va bien, merci ! Et toi ?", "sender": "other"},
    {"content": "Je vais bien aussi, merci !", "sender": "user"}
]

messages = []
messages_chiffres = []

@app.route('/')
def index():
    return render_template('LLBhub.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        nom = request.form['user_nom']
        prenom = request.form['user_prenom']
        mdp = request.form['user_mdp']
        m = hashlib.sha256(mdp.encode()).hexdigest()

        list_tuple_nom = requete("SELECT nom, prenom FROM eleves;")
        list_tuple_mdp = requete("SELECT id_eleves,mdp FROM mdp;")

        for i in range(len(list_tuple_nom)):
            for y in range(len(list_tuple_mdp)):
                if list_tuple_nom[i] == (str(nom), str(prenom)) and list_tuple_mdp[y][1] == str(m):
                    return redirect(url_for('accueil'))

        error_message = 'Identifiant ou mot de passe incorrect.'
        return render_template("Login.html", error=error_message)
    else:
        return render_template("Login.html")


@app.route('/mdp_oublie')
def mdp_oublie():
    return render_template('mdp.html')

@app.route('/accueil')
def accueil():
    return render_template("Page d'accueil.html")

@app.route('/log')
def log():
    return render_template("Login.html")

@app.route('/signin', methods=['GET', 'POST'])
def signin():
    if request.method == 'POST':
        id = request.form['user_id']
        email = request.form['user_mail']
        mdp = request.form['user_mdp']
        m = hashlib.sha256(mdp.encode()).hexdigest()

        list_tuple_id = requete(f"SELECT id_pronote FROM id_pronote")
        lst_id = []
        for i in range(len(list_tuple_id)):
            lst_id.append(list_tuple_id[i][0])
            if id in lst_id:
                id_eleve = requete(f"SELECT id_eleve FROM id_pronote WHERE id_pronote='{id}';")
                requete_insert("UPDATE eleves SET email = ? WHERE id_eleves = ?;", (email, id_eleve[0][0]))
                requete_insert("INSERT INTO mdp(id_eleves, mdp) VALUES(?, ?);", (id_eleve[0][0], m))
                return redirect(url_for('log'))

    return render_template("Login.html")


@app.route('/send_message', methods=['POST'])
def sent_message():
    message = request.form['message']
    if message:
        messages_whatsapp.append({"content": message, "sender": "user"})
        message_chiffre = hashlib.sha256(message.encode()).hexdigest()
        print(message_chiffre)
    return '', 204

@app.route('/get_messages', methods=['GET'])
def get_messages():
    return render_template('messages.html', messages=messages_whatsapp)

@app.route('/deconnexion')
def deconnexion():
    return render_template('LLBhub.html')

@app.route('/messagerie')
def messagerie():
    return render_template('groupe.html')

@app.route('/logout')
def logout():
    return render_template('LLBhub.html')

@app.route('/mon_profil')
def mon_profil():
    return render_template('Mon profil.html')

if __name__ == '__main__':
    app.run(debug=True)
