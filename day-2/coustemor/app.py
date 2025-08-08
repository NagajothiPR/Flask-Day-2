from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

# Store feedbacks in memory (can be replaced with database)
feedback_list = []

# HTML templates
form_html = """
<h2>Customer Feedback Form</h2>
<form method="POST" action="/submit-feedback">
  Name: <input type="text" name="name"><br><br>
  Email: <input type="email" name="email"><br><br>
  Message: <textarea name="message"></textarea><br><br>
  <input type="submit" value="Submit">
</form>
"""

thank_you_html = """
<h3>Thank you for your feedback!</h3>
<a href="/feedback-form">Submit another</a>
"""

@app.route('/feedback-form')
def feedback_form():
    return render_template_string(form_html)

@app.route('/submit-feedback', methods=['POST'])
def submit_feedback():
    name = request.form.get('name')
    email = request.form.get('email')
    message = request.form.get('message')
    
    # Save feedback
    feedback_list.append({'name': name, 'email': email, 'message': message})
    
    return redirect('/thank-you')

@app.route('/thank-you')
def thank_you():
    return render_template_string(thank_you_html)

@app.route('/feedbacks')
def view_feedbacks():
    user = request.args.get('user')
    if user:
        filtered = [f for f in feedback_list if f['name'].lower() == user.lower()]
        return {"feedbacks": filtered}
    return {"feedbacks": feedback_list}

@app.route('/user/<username>')
def user_page(username):
    return f"<h3>Hello, {username.title()}! Thanks for visiting your feedback page.</h3>"

if __name__ == '__main__':
    app.run(debug=True)
