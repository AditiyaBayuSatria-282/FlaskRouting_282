from flask import Flask, request
import sqlite3

app = Flask(__name__)

# Membuat tabel database
try:
    connect = sqlite3.connect('database.db')
    connect.execute(
        'CREATE TABLE IF NOT EXISTS PARTICIPANTS (name TEXT, email TEXT, city TEXT, country TEXT, phone TEXT)')
    connect.close()
    print("Database created successfully!")
except Exception as e:
    print(f"Database error: {e}")

@app.route('/')
@app.route('/home')
def index():
    print("Index route accessed!")
    html_content = '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Flask and SQLite</title>
    </head>
    <body>
        <h1>Build Web App Using Flask and SQLite</h1>
        <button onclick="window.location.href='/join'">Fill form to get updates</button>
        <button onclick="window.location.href='/participants'">Check participant list</button>
        <p>Home Page of App</p>
    </body>
    </html>
    '''
    return html_content

@app.route('/join', methods=['GET', 'POST'])
def join():
    print(f"Join route accessed! Method: {request.method}")
    
    if request.method == 'POST':
        try:
            name = request.form['name']
            email = request.form['email']
            city = request.form['city']
            country = request.form['country']
            phone = request.form['phone']
            
            with sqlite3.connect("database.db") as users:
                cursor = users.cursor()
                cursor.execute("INSERT INTO PARTICIPANTS (name,email,city,country,phone) VALUES (?,?,?,?,?)",
                               (name, email, city, country, phone))
                users.commit()
            
            print(f"Data inserted: {name}, {email}")
            
            return f'''
            <!DOCTYPE html>
            <html>
            <head>
                <title>Success</title>
            </head>
            <body>
                <h1>Data Successfully Added!</h1>
                <p><strong>Name:</strong> {name}</p>
                <p><strong>Email:</strong> {email}</p>
                <p><strong>City:</strong> {city}</p>
                <p><strong>Country:</strong> {country}</p>
                <p><strong>Phone:</strong> {phone}</p>
                <button onclick="window.location.href='/'">Back to Home</button>
                <button onclick="window.location.href='/participants'">View Participants</button>
            </body>
            </html>
            '''
        except Exception as e:
            print(f"Error inserting data: {e}")
            return f"<h1>Error: {e}</h1>"
    
    else:
        return '''
        <!DOCTYPE html>
        <html>
        <head>
            <title>Join - Flask and SQLite</title>
        </head>
        <body>
            <h2>For route: http://127.0.0.1:5000/join</h2>
            <p>Here we are adding new data to the database.</p>
            
            <form action="/join" method="POST">
                <label>Enter Name:</label>
                <input type="text" name="name" required><br><br>
                
                <label>Enter Email:</label>
                <input type="email" name="email" required><br><br>
                
                <label>Enter City:</label>
                <input type="text" name="city" required><br><br>
                
                <label>Enter Country:</label>
                <input type="text" name="country" required><br><br>
                
                <label>Enter phone num:</label>
                <input type="text" name="phone" required><br><br>
                
                <button type="submit">Submit</button>
                <button type="button" onclick="window.location.href='/'">Cancel</button>
            </form>
        </body>
        </html>
        '''

@app.route('/participants')
def participants():
    print("Participants route accessed!")
    
    try:
        connect = sqlite3.connect('database.db')
        cursor = connect.cursor()
        cursor.execute('SELECT * FROM PARTICIPANTS')
        data = cursor.fetchall()
        connect.close()
        
        print(f"Found {len(data)} participants")
        
        table_rows = ""
        if data:
            for row in data:
                table_rows += f'''
                <tr>
                    <td>{row[0]}</td>
                    <td>{row[1]}</td>
                    <td>{row[2]}</td>
                    <td>{row[3]}</td>
                    <td>{row[4]}</td>
                </tr>
                '''
        else:
            table_rows = '''
                <tr>
                    <td colspan="5">No participants yet. Add some data first!</td>
                </tr>
            '''
        
        return f'''
        <!DOCTYPE html>
        <html>
        <head>
            <title>Participants - Flask and SQLite</title>
        </head>
        <body>
            <h2>For route: http://127.0.0.1:5000/participants</h2>
            
            <table border="1">
                <thead>
                    <tr>
                        <th>Name</th>
                        <th>Email</th>
                        <th>City</th>
                        <th>Country</th>
                        <th>Phone Number</th>
                    </tr>
                </thead>
                <tbody>
                    {table_rows}
                </tbody>
            </table>
            
            <p>List of Participants</p>
            
            <button onclick="window.location.href='/'">Back to Home</button>
            <button onclick="window.location.href='/join'">Add New Participant</button>
        </body>
        </html>
        '''
    except Exception as e:
        print(f"Error in participants: {e}")
        return f"<h1>Error: {e}</h1>"


if __name__ == '__main__':
    print("Starting Flask app...")
    app.run(debug=True, host='127.0.0.1', port=5000)