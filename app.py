from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Our temporary database (just like the CLI version)
tasks = []

@app.route('/')
def index():
    # Show the webpage and pass the tasks list to the HTML
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():
    # Get the text from the HTML form and add it to our list
    new_task = request.form.get('task')
    if new_task:
        tasks.append(new_task)
    # Redirect back to the main page to see the update
    return redirect(url_for('index'))

@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    # Remove the task by its index number
    if 0 <= task_id < len(tasks):
        tasks.pop(task_id)
    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(debug=True)