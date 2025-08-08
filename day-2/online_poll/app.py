from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

# In-memory vote storage
votes = []

# HTML Poll Form
poll_form_html = """
<h2>Vote for Your Favorite Option</h2>
<form method="POST" action="/vote">
  Name: <input type="text" name="name"><br><br>
  <label>Select an option:</label><br>
  <input type="radio" name="option" value="A"> Option A<br>
  <input type="radio" name="option" value="B"> Option B<br>
  <input type="radio" name="option" value="C"> Option C<br><br>
  <input type="submit" value="Vote">
</form>
"""

@app.route('/poll')
def show_poll():
    return render_template_string(poll_form_html)

@app.route('/vote', methods=['POST'])
def cast_vote():
    name = request.form.get('name')
    option = request.form.get('option')

    votes.append({'name': name, 'option': option})

    return redirect(url_for('poll_result'))

@app.route('/result')
def poll_result():
    option = request.args.get('option')
    if option:
        count = sum(1 for v in votes if v['option'] == option)
        return f"<h3>Total votes for Option {option}: {count}</h3>"
    else:
        # Show all options count
        summary = {}
        for v in votes:
            summary[v['option']] = summary.get(v['option'], 0) + 1
        return {"total_votes": summary}

@app.route('/voter/<name>')
def voter_info(name):
    for v in votes:
        if v['name'].lower() == name.lower():
            return f"<h3>{name.title()} voted for Option {v['option']}</h3>"
    return f"<h3>No vote found for {name.title()}</h3>"

if __name__ == '__main__':
    app.run(debug=True)
