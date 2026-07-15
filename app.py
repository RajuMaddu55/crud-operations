from flask import Flask,render_template

app = Flask("__name__")

@app.route("/")
def index():
     return render_template("index.html")

@app.route("/createCustomer")
def create():
     return render_template("createCustomer.html")

@app.route("/updateCustomer")
def update():
     return render_template("updateCustomer.html")

@app.route("/deleteCustomer")
def delete():
     return render_template("deleteCustomer.html")
     
@app.route("/viewCustomers")
def view():
     return render_template("viewCustomer.html")


if __name__ == "__main__":
     app.run(debug=True)




