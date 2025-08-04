from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

options = ['rock', 'paper', 'scissors']

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/play', methods=['POST'])
def play():
    user_choice = request.json['choice']
    computer_choice = random.choice(options)

    if user_choice == computer_choice:
        result = 'draw'
    elif (
        (user_choice == 'rock' and computer_choice == 'scissors') or
        (user_choice == 'paper' and computer_choice == 'rock') or
        (user_choice == 'scissors' and computer_choice == 'paper')
    ):
        result = 'win'
    else:
        result = 'lose'

    return jsonify({
        'user': user_choice,
        'computer': computer_choice,
        'result': result
    })

if __name__ == '__main__':
    app.run(debug=True)
