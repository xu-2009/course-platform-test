from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html", active_page="home")


@app.route("/courses")
def courses():
    course_list = [
        {
            "title": "Python for Beginners",
            "description": "Build a strong foundation in Python with hands-on exercises and mini projects.",
            "link": "/course/python",
            "button": "View Details",
        },
        {
            "title": "Web Development Bootcamp",
            "description": "Learn HTML, CSS, JavaScript, and modern frontend practices for real-world websites.",
            "link": "#",
            "button": "Explore Course",
        },
        {
            "title": "Data Analysis Essentials",
            "description": "Analyze, visualize, and interpret data using practical tools and workflows.",
            "link": "#",
            "button": "Explore Course",
        },
        {
            "title": "UI/UX Design Fundamentals",
            "description": "Understand user-centered design, wireframes, and interface design best practices.",
            "link": "#",
            "button": "Explore Course",
        },
        {
            "title": "Digital Marketing Strategy",
            "description": "Master core marketing channels, campaign planning, and performance optimization.",
            "link": "#",
            "button": "Explore Course",
        },
        {
            "title": "Cloud Computing Basics",
            "description": "Discover cloud concepts, deployment models, and scalable application principles.",
            "link": "#",
            "button": "Explore Course",
        },
    ]
    return render_template("courses.html", courses=course_list, active_page="courses")


@app.route("/course/python")
def course_python():
    outline = [
        "Python syntax, variables, and data types",
        "Conditions, loops, and functions",
        "Lists, dictionaries, tuples, and sets",
        "Object-oriented programming fundamentals",
        "Working with files and handling errors",
        "Building a practical project from scratch",
    ]
    return render_template("course_python.html", outline=outline, active_page="courses")


@app.route("/pricing")
def pricing():
    plans = [
        {
            "name": "Basic",
            "price": "$19/mo",
            "features": [
                "Access to 5 beginner courses",
                "Community support",
                "Downloadable resources",
            ],
        },
        {
            "name": "Pro",
            "price": "$49/mo",
            "features": [
                "Unlimited course access",
                "Project-based learning paths",
                "Priority email support",
            ],
        },
        {
            "name": "Premium",
            "price": "$99/mo",
            "features": [
                "Everything in Pro",
                "1-on-1 mentor sessions",
                "Certificate preparation guidance",
            ],
        },
    ]
    return render_template("pricing.html", plans=plans, active_page="pricing")


@app.route("/contact", methods=["GET", "POST"])
def contact():
    success = False
    submitted_name = ""

    if request.method == "POST":
        submitted_name = request.form.get("name", "").strip()
        success = True

    return render_template(
        "contact.html",
        active_page="contact",
        success=success,
        submitted_name=submitted_name,
    )


if __name__ == "__main__":
    app.run(debug=True)