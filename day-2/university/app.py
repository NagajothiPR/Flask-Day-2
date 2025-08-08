from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

# Sample course data
courses = [
    {"code": "CS101", "name": "Intro to Computer Science", "dept": "CS"},
    {"code": "EE102", "name": "Basics of Electronics", "dept": "EE"},
    {"code": "ME103", "name": "Thermodynamics", "dept": "ME"},
    {"code": "CS104", "name": "Data Structures", "dept": "CS"}
]

# Registered students
registrations = []

@app.route('/courses')
def list_courses():
    dept = request.args.get('dept')
    if dept:
        filtered = [c for c in courses if c['dept'].lower() == dept.lower()]
        return {"filtered_courses": filtered}
    return {"all_courses": courses}

# Registration form HTML
registration_form_html = """
<h2>Course Registration</h2>
<form method="POST" action="/register">
  Student Name: <input type="text" name="name"><br><br>
  Course Code: <input type="text" name="code"><br><br>
  <input type="submit" value="Register">
</form>
"""

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name')
        code = request.form.get('code')

        registrations.append({
            'student': name,
            'course': code
        })

        return redirect(url_for('confirm_registration', name=name))

    return render_template_string(registration_form_html)

@app.route('/confirm-registration/<name>')
def confirm_registration(name):
    return f"<h3>{name.title()}, your course registration has been confirmed!</h3>"

if __name__ == '__main__':
    app.run(debug=True)
