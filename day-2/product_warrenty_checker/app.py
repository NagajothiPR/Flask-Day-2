from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

# Sample product warranty database
warranty_db = {
    "ABC123": "Valid until Dec 2025",
    "XYZ789": "Expired",
    "LMN456": "Valid until July 2026"
}

# HTML form for serial number input
warranty_form_html = """
<h2>Check Product Warranty</h2>
<form method="POST" action="/check-warranty">
  Enter Product Serial Number: <input type="text" name="serial"><br><br>
  <input type="submit" value="Check Warranty">
</form>
"""

@app.route('/check-warranty', methods=['GET', 'POST'])
def check_warranty():
    if request.method == 'POST':
        serial = request.form.get('serial')
        return redirect(url_for('warranty_result', serial=serial))
    return render_template_string(warranty_form_html)

@app.route('/result')
def warranty_result():
    serial = request.args.get('serial')
    status = warranty_db.get(serial.upper(), "Not found in our system.")
    return f"<h3>Warranty Status for {serial.upper()}: {status}</h3>"

@app.route('/warranty/<product>')
def warranty_lookup(product):
    status = warranty_db.get(product.upper(), "No warranty info available.")
    return f"<h3>Warranty Info for {product.upper()}: {status}</h3>"

if __name__ == '__main__':
    app.run(debug=True)
