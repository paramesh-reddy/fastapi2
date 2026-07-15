from fastapi import FastAPI
app=FastAPI()

'''
Usage: Application Root Request
Rest API URL: http://127.0.0.1:8000/
Method Type:GET
Requried Fields:None
Access Type:public
'''
@app.get("/")
def root_request():
    return {'msg':True}


'''
Usage: create new User
Rest API URL: http://127.0.0.1:8000/create
Method Type:POST
Requried Fields:uid,uname,age
Access Type:public
'''
@app.post("/create")
def create_new_User():
    return {"msg":"New User created successfully"}