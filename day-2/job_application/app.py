from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

# In-memory application storage
applications = []

# HTML form for applying
apply_form_html = """
<h2>Job Application Form</h2>
<form method="POST" action="/submit-application">
  Name: <input type="text" name="name"><br><br>
  Email: <input type="email" name="email"><br><br>
  Position: <input type="text" name="position"><br><br>
  <input type="submit" value="Apply">
</form>
"""

@app.route('/apply')
def apply():
    return render_template_string(apply_form_html)

@app.route('/submit-application', methods=['POST'])
def submit_application():
    name = request.form.get('name')
    email = request.form.get('email')
    position = request.form.get('position')

    # Store application
    applications.append({
        'name': name,
        'email': email,
        'position': position
    })

    return redirect(url_for('application_status'))

@app.route('/application-status')
def application_status():
    return "<h3>Application received! We will contact you soon.</h3>"

@app.route('/applications')
def view_applications():
    position = request.args.get('position')
    if position:
        filtered = [a for a in applications if a['position'].lower() == position.lower()]
        return {"applications": filtered}
    return {"applications": applications}

@app.route('/applicant/<name>')
def view_applicant(name):
    for app in applications:
        if app['name'].lower() == name.lower():
            return {
                "name": app['name'],
                "email": app['email'],
                "position": app['position']
            }
    return {"error": "Applicant not found"}

if __name__ == '__main__':
    app.run(debug=True)
