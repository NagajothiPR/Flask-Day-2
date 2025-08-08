from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

# In-memory booking and deals
bookings = []
deals = [
    {"destination": "paris", "discount": "20% off"},
    {"destination": "tokyo", "discount": "15% off"},
    {"destination": "new york", "discount": "10% off"}
]

# HTML booking form
booking_form_html = """
<h2>Travel Booking Enquiry</h2>
<form method="POST" action="/booking">
  Name: <input type="text" name="name"><br><br>
  Destination: <input type="text" name="destination"><br><br>
  Travel Date: <input type="date" name="date"><br><br>
  <input type="submit" value="Submit">
</form>
"""

@app.route('/booking', methods=['GET', 'POST'])
def booking():
    if request.method == 'POST':
        name = request.form.get('name')
        destination = request.form.get('destination')
        date = request.form.get('date')

        bookings.append({
            'name': name,
            'destination': destination,
            'date': date
        })

        return redirect(url_for('booking_confirm', name=name))

    return render_template_string(booking_form_html)

@app.route('/booking/confirm/<name>')
def booking_confirm(name):
    return f"<h3>Thank you, {name.title()}! Your travel enquiry has been received.</h3>"

@app.route('/deals')
def travel_deals():
    destination = request.args.get('destination')
    if destination:
        filtered = [d for d in deals if d['destination'].lower() == destination.lower()]
        return {"deals": filtered}
    return {"deals": deals}

if __name__ == '__main__':
    app.run(debug=True)
