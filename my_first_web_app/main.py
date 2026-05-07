from flask import Flask

web_app = Flask(__name__)

@web_app.route("/")
def home():
    return "Hello Chetta manishi... "

if __name__ == "__main__":
    web_app.run(host="0.0.0.0", port=5000, debug=True)