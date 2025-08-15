# Create a simple blog platform with user authentication, where registered users can create, edit, and view their own blog posts. 
# Additionally, there should be a public page displaying all published blogs.


import pymongo
from flask import Flask, render_template, request, redirect

app=Flask('blogpage')

client=pymongo.MongoClient("mongodb+srv://merexlawson:<classPassword>@cluster0.c1lyf.mongodb.net/")
db=client.blogpage

@app.route('/', methods=['GET','POST'])
def home():
    if request.method=='POST':
        if 'register' in request.form:
            print("register")
        if 'login' in request.form:
            print('login')
        return redirect('/')
    if request.method=='GET':
        return render_template('home.html')


app.run(debug=True)