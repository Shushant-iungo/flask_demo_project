from flask import Flask, render_template, jsonify, request, json, flash, redirect
from flask_sqlalchemy import SQLAlchemy
import os



app = Flask(__name__)




app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:123@localhost:5432/employeeDb'
app.secret_key = 'hajkhbchdfjgfd'


db = SQLAlchemy(app)



class Employee(db.Model):
    __tablename__ = "employeeRecords"
    __table_args__ = {'extend_existing': True} #will check if the particular table is exist the DB then it will not going to create new table by the same name.

    Id = db.Column(db.Integer, primary_key=True)
    Name = db.Column(db.String(100), nullable=False)
    Email = db.Column(db.String(120), nullable=False)
    Phone_No = db.Column(db.Integer, nullable=False)
    Department = db.Column(db.String(100), nullable=False)

with app.app_context():
    db.create_all() #This is used to create all the tables in the database 

@app.route('/new_employee_registration')
def new_employee():
    return render_template('form.html')


employees= {}


@app.route('/store_employee_record', methods=['POST'])
def stored_emp_record():


    # Fetching the data form the HTML file.
    data = request.form  #this will take all the data from the form and store it in the data  variable.
    id = data.get('id')
    name = data.get('name')
    email = data.get('email')
    phoneNo = data.get('phoneNo')
    department = data.get('department')


    employees[id] = {
        'Name' : name,
        'Email' : email,
        'Phone number' : phoneNo,
        'Department' : department
    }


    # print(employees)


    with open('static/data/employee.json', 'w') as file:
        json.dump(employees, file, indent=4)

    employee = Employee(Id = id, Name = name, Email = email, Phone_No = phoneNo, Department = department)

    db.session.add(employee)
    db.session.commit()

    # flash('Employee Data inserted sucessfully')

    return redirect('/dashboard')


@app.route('/employeeDetails/<int:id>')
def individualEmployeDetails(id):
    singleEmpDetail = Employee.query.get(id)
    employees = Employee.query.all()
    return render_template('dashboard.html', singleEmpDetail = singleEmpDetail, employees = employees)


@app.route('/delete_employee/<int:emp_id>')
def delete_emp(emp_id):
    employee = Employee.query.get_or_404(emp_id)
    db.session.delete(employee)
    db.session.commit()
    return redirect('/dashboard')


@app.route('/update_employee/<int:id>', methods=['POST'])
def update_employee(id):
    employee = Employee.query.get_or_404(id)
    employee.Name = request.form['name']
    employee.Email = request.form['email']
    employee.Phone_No = request.form['phoneNo']
    employee.Department = request.form['department']
    db.session.commit()
    return redirect('/dashboard')



@app.route('/')
def hello():
    return 'Hello This is my first flask application.'


@app.route('/dashboard')
def dashboard():
    employees = Employee.query.all() #This will fetch all the records from the database 

    return render_template('dashboard.html', employees = employees, singleEmpDetail=None)


@app.route('/image')
def image():
    return "<img src='/static/cat.jpg' width='250px' height='250px'/>"


@app.route('/number/<int:d>')
def sum(d):
    # return f'{int(d) * int(d)} is the sqaure of the {d}'
    return render_template('demo.html', inputVlaue = d)


@app.route('/sum/<int:a>/<int:b>')
def add(a,b):
    # return f'{a+b} is the addition of the {a} & {b}'
    return render_template('dashboard.html', a=a, b=b)




# global employees
# employees = {
#     100: {'Name' : 'Jose', 'Emp_id' : 12, 'Department' : 'Software Development'},
#     101: {'Name' : 'Dan', 'Emp_id' : 15, 'Department' : 'Power BI developer'},
#     102: {'Name' : 'Matt', 'Emp_id' : 11, 'Department' : 'Flutter developer'}
# }


@app.route('/employee/<int:id>', methods=['GET'])
def employee_details(id):
    return employees.get(id).get('Department')


@app.route('/employee', methods=['GET'])
def all_employee_details():
    return jsonify(employees)


@app.route('/emp/<int:id>')
def delete_employee_record(id):
    employees.pop(id)
    return jsonify(employees)




if __name__ == "__main__":
    port = int(os.environ.get("PORT", 4000))
    app.run(host="0.0.0.0", port=port)

