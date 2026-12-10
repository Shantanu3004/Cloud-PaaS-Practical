
from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html>
    <head>
        <title>My First Cloud Application</title>
    </head>
    <body style="text-align:center;
                 font-family:Arial;
                 margin-top:100px;">

        <h1>Welcome to Cloud Computing!</h1>

        <h2>My First PaaS Application</h2>

        <p>Successfully deployed using
        Python Flask and Render.</p>

        <h3>TY B.Tech DevOps Practical</h3>

    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(debug=True)
