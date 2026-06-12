from flask import Flask
from flask import render_template
from flask import request

app = Flask(__name__)

@app.route(
'/',
methods=['GET','POST']
)

def chatbot():

    reply=""

    if request.method=='POST':

        msg=request.form['message']

        msg=msg.lower()

        if msg=="hi":
            reply="Hello!"

        elif msg=="how are you":
            reply="I am fine"

        elif msg=="bye":
            reply="Goodbye!"

        elif msg=="who are you":
            reply="I am AI Chatbot"
        elif msg=="good morning":
            reply="Good Morning!"

        elif msg=="thank you":
            reply="Welcome!"

        elif msg=="python":
           reply="Python is a programming language"

        else:
            reply="Sorry I don't understand"

    return render_template(
        'index.html',
        answer=reply
    )

if __name__=="__main__":

    app.run(
        debug=True
    )