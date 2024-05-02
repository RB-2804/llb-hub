from flask import Flask, request, jsonify

app = Flask(__name__)

texts = []

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        text = request.form['text']
        texts.append(text)
        return 'Text added successfully!'
    else:
        return jsonify(texts)

if __name__ == '__main__':
    app.run(debug=True)