from flask import Flask, render_template, request
import json
import csv

app = Flask(__name__)

@app.route('/')
def home_page():
    return render_template('index.html')

@app.route('/<string:page_name>')
def index(page_name):
    return render_template(page_name)

# def write_to_file(data):
#     with open('database.txt', mode='a',encoding='utf-8') as db:
#         email = data['email']
#         subject = data['subject']
#         message = data['message']
#         # json_format =  json.dump(data,db)
#         # db.write('\n')
#         file = db.write(f'{{\n "email": "{email}",\n  "subject": "{subject}",\n  "message": "{message}" \n}},\n')

def write_to_csv(data):
    with open('database.csv', mode='a', encoding='utf-8',newline='') as database2:
        email = data['email']
        subject = data['subject']
        message = data['message']
        csv_writer = csv.writer(database2, delimiter=',',quotechar='"', quoting=csv.QUOTE_MINIMAL)
        csv_writer.writerow([email,subject,message])

@app.route('/submit_form', methods=['POST', 'GET'])
def submit_form():
    if request.method == 'POST':
        try:
            data = request.form.to_dict()
            write_to_csv(data)
            print(data)
            return render_template('thankyou.html')
        except:
            return f'Did not save the database!'
    else:
        return 'something went wrong'