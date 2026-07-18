#Importing Libraries

from flask import Flask,render_template,request
import os
import psycopg2
from dotenv import load_dotenv
#Loading Environment Variables
load_dotenv()
#Making flask app variable
app=Flask(__name__)
#Making Connection Variable
conn=psycopg2.connect(host=os.getenv("DB_HOST"),database=os.getenv("DB_NAME"),user=os.getenv("DB_USER"),password=os.getenv("DB_PASSWORD"),port=os.getenv("DB_PORT"))
#Making route for home page
@app.route("/")
def home():
	return render_template("index.html")
#Making route for Submit:
@app.route("/submit",methods=["POST"])
def submit():
	name=request.form["age"]
	email=request.form["email"]
	age=request.form["age"]
	course=request.form["course"]
	city=request.form["city"]
	cur=conn.cursor()
	cur.execute("INSERT into students(name,email,age,course,city) VALUES(%s,%s,%s,%s,%s)",(name,email,age,course,city))
	conn.commit()
	cur.close()
	return "Data Saved"
if __name__=="__main__":
	app.run(debug=True)