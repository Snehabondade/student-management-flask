from flask import Flask
from route.student_route import student_bp

app = Flask(__name__, template_folder="templates", static_folder="static")
app.register_blueprint(student_bp, url_prefix="/api")

if __name__ == "__main__":
    print(app.url_map)        # 👈 WILL print now
       # 👈 disable reloader(temporarely)
    app.run(debug=True)

