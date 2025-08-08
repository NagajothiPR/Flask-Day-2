from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

# In-memory mood logs
mood_logs = []

# HTML form to log mood
mood_form_html = """
<h2>Daily Mood Logger</h2>
<form method="POST" action="/mood-result">
  Name: <input type="text" name="name"><br><br>
  Mood:
  <select name="mood">
    <option value="happy">Happy</option>
    <option value="sad">Sad</option>
    <option value="anxious">Anxious</option>
    <option value="excited">Excited</option>
  </select><br><br>
  Reason: <input type="text" name="reason"><br><br>
  <input type="submit" value="Log Mood">
</form>
"""

@app.route('/log-mood')
def log_mood():
    return render_template_string(mood_form_html)

@app.route('/mood-result', methods=['POST'])
def mood_result():
    name = request.form.get('name')
    mood = request.form.get('mood')
    reason = request.form.get('reason')

    mood_logs.append({
        'name': name,
        'mood': mood,
        'reason': reason
    })

    return redirect(url_for('thank_you_mood', name=name))

@app.route('/thank-you/<name>')
def thank_you_mood(name):
    return f"<h3>Thank you, {name.title()}! Your mood has been recorded.</h3>"

@app.route('/logs')
def view_logs():
    mood = request.args.get('mood')
    if mood:
        filtered = [log for log in mood_logs if log['mood'].lower() == mood.lower()]
        return {"logs": filtered}
    return {"logs": mood_logs}

if __name__ == '__main__':
    app.run(debug=True)
