from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

# In-memory RSVP storage
guest_list = []

# HTML form for RSVP
rsvp_form_html = """
<h2>Event RSVP Form</h2>
<form method="POST" action="/rsvp-confirm">
  Name: <input type="text" name="name"><br><br>
  Email: <input type="email" name="email"><br><br>
  Will you attend? 
  <select name="attending">
    <option value="yes">Yes</option>
    <option value="no">No</option>
  </select><br><br>
  <input type="submit" value="Submit RSVP">
</form>
"""

@app.route('/rsvp')
def rsvp():
    return render_template_string(rsvp_form_html)

@app.route('/rsvp-confirm', methods=['POST'])
def rsvp_confirm():
    name = request.form.get('name')
    email = request.form.get('email')
    attending = request.form.get('attending')

    guest_list.append({
        'name': name,
        'email': email,
        'attending': attending
    })

    return redirect(url_for('thank_you_guest', name=name))

@app.route('/thank-you/<name>')
def thank_you_guest(name):
    return f"<h3>Thank you, {name.title()}! Your RSVP has been recorded.</h3>"

@app.route('/guests')
def view_guests():
    attending = request.args.get('attending')
    if attending:
        filtered = [g for g in guest_list if g['attending'].lower() == attending.lower()]
        return {"guests": filtered}
    return {"guests": guest_list}

if __name__ == '__main__':
    app.run(debug=True)
