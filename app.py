from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/music', methods=['POST'])
def music_result():
    genre = request.form.get('genre')
    artist = request.form.get('artist')
    mood = request.form.get('mood')

    return render_template(
        'result.html',
        genre=genre,
        artist=artist,
        mood=mood
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)