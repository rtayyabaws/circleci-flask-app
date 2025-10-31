from flask import Flask

app = Flask(__name__)

@app.get("/")
def hello():
    return {"message": "Hello from Flask via CircleCI -> AWS App Runner!"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
