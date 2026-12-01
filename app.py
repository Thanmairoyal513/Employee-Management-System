from flask import Flask, render_template, request, redirect

app = Flask(__name__)

employees = [
    {"id": 1, "name": "Thanmai", "role": "Software Developer", "salary": 50000},
    {"id": 2, "name": "Rahul", "role": "Designer", "salary": 45000},
]

@app.route('/')
def home():
    return render_template('index.html', employees=employees)

@app.route('/add', methods=['POST'])
def add_employee():
    name = request.form['name']
    role = request.form['role']
    salary = request.form['salary']
    new_id = len(employees) + 1
    employees.append({"id": new_id, "name": name, "role": role, "salary": salary})
    return redirect('/')

@app.route('/delete/<int:id>')
def delete_employee(id):
    global employees
    employees = [e for e in employees if e['id'] != id]
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
