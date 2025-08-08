from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

# In-memory bug tracker (auto-increment ID)
bugs = []
bug_id_counter = 1

# Bug report form
bug_form_html = """
<h2>Bug Report Form</h2>
<form method="POST" action="/submit-report">
  Title: <input type="text" name="title"><br><br>
  Description: <textarea name="description"></textarea><br><br>
  Priority:
  <select name="priority">
    <option value="low">Low</option>
    <option value="medium">Medium</option>
    <option value="high">High</option>
  </select><br><br>
  <input type="submit" value="Submit Bug">
</form>
"""

@app.route('/report')
def report_bug():
    return render_template_string(bug_form_html)

@app.route('/submit-report', methods=['POST'])
def submit_report():
    global bug_id_counter

    title = request.form.get('title')
    description = request.form.get('description')
    priority = request.form.get('priority')

    bug = {
        'id': bug_id_counter,
        'title': title,
        'description': description,
        'priority': priority
    }

    bugs.append(bug)
    bug_id_counter += 1

    return redirect('/report-confirm')

@app.route('/report-confirm')
def report_confirm():
    return "<h3>Your bug report has been submitted successfully!</h3>"

@app.route('/bugs')
def view_bugs():
    priority = request.args.get('priority')
    if priority:
        filtered = [b for b in bugs if b['priority'].lower() == priority.lower()]
        return {"filtered_bugs": filtered}
    return {"all_bugs": bugs}

@app.route('/bug/<int:id>')
def bug_details(id):
    for bug in bugs:
        if bug['id'] == id:
            return {
                "id": bug['id'],
                "title": bug['title'],
                "description": bug['description'],
                "priority": bug['priority']
            }
    return {"error": "Bug not found"}

if __name__ == '__main__':
    app.run(debug=True)
