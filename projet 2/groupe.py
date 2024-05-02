from flask import Flask, render_template, request
import hashlib

def requete_insert(r,v):
    """
    E : r est de type str / la requete a éxécuter
    S : reponse est une liste de tuple / le résultat de la requete
    """
    connexion = sqlite3.connect("BDD.db")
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

messages = []
messages_chiffres = []

@app.route('/')
def index():
    return render_template('groupe.html')

@app.route('/send_message', methods=['POST'])
def sent_message():
    message = request.form['message']
    if message:
        messages.append(message)
        message_chiffre = hashlib.sha256(message.encode()).hexdigest()
        messages_chiffres.append(message_chiffre)

        print(messages)
        print(messages_chiffres)
    return '', 204

@app.route('/get_messages', methods=['GET'])
def get_messages():
    return render_template('messages.html', messages=messages)

if __name__ == '__main__':
    app.run(debug=True)
