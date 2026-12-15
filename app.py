
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>College FAQ Helper</h1><p>Welcome to our college FAQ application.</p>"

@app.route("/about")
def about():
    return "<h1>About</h1><p>This application helps students find college information.</p>"

@app.route("/faq")
def faq():
    return "<h1>FAQ</h1><p>Find answers to common college questions.</p>"

@app.route("/library")
def library():
    return "<h1>Library</h1><p>Library timings: 8:30 AM to 6:00 PM.</p>"

@app.route("/admission")
def admission():
    return "<h1>Admission</h1><p>Contact the admission office for details.</p>"

@app.route("/courses")
def courses():
    return "<h1>Courses</h1><p>We offer various undergraduate courses.</p>"

@app.route("/contact")
def contact():
    return "<h1>Contact</h1><p>Contact your college office for assistance.</p>"

@app.route("/events")
def events():
    return "<h1>Events</h1><p>Check here for upcoming college events.</p>"

@app.route("/exam")
def exam():
    return "<h1>Exam Information</h1><p>Check the exam timetable and hall ticket details.</p>"

@app.route("/placements")
def placements():
    return "<h1>Placements</h1><p>Find information about placement opportunities.</p>"

if __name__ == "__main__":
    app.run(debug=True)
