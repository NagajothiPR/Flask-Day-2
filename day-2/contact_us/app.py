from flask import Flask, request, redirect, url_for, render_template_string, flash

app = Flask(__name__)
app.secret_key = 'secret123'  # Needed for flashing messages

# In-memory contact message storage
contact_messages = []

# HTML form
contact_form_html = """
<h2>Contact Us</h2>
<form method="POST" action="/submit?source=homepage">
  Name: <input type="text" name="name"><br><br>
  Email: <input type="email" name="email"><br><br>
  Department:
  <select name="department">
    <option value="sales">Sales</option>
    <option value="support">Support</option>
    <option value="hr">HR</option>
  </select><br><br>
  Message: <textarea name="message"></textarea><br><br>
  <input type="submit" value="Send">
</form>
"""

# Thank-you template
thank_you_html = """
<h3>Thank you for contacting us!</h3>
{% with messages = get_flashed_messages() %}
  {% if messages %}
    <ul>
    {% for message in messages %}
      <li>{{ message }}</li>
    {% endfor %}
    </ul>
  {% endif %}
{% endwith %}
"""

@app.route('/contact')
def contact():
    return render_template_string(contact_form_html)

@app.route('/submit', methods=['POST'])
def submit_contact():
    name = request.form.get('name')
    email = request.form.get('email')
    department = request.form.get('department')
    message = request.form.get('message')
    source = request.args.get('source')

    contact_messages.append({
        'name': name,
        'email': email,
        'department': department,
        'message': message,
        'source': source
    })

    flash(f"Message submitted successfully from {source}")
    return redirect('/contact/thank-you')

@app.route('/contact/thank-you')
def contact_thank_you():
    return render_template_string(thank_you_html)

@app.route('/contact/<department>')
def department_contact(department):
    return f"<h3>Welcome to the {department.title()} Department Contact Page!</h3>"

if __name__ == '__main__':
    app.run(debug=True)
