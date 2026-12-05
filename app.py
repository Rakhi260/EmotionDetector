#allows your api accept image uploads from web page or clients
from fastapi import FastAPI, UploadFile, File, Request #fastapi : framework used to build api, uploadfile : allows users to upload files, file: tells fastapi that the input is file
from fastapi.responses import HTMLResponse #allows fastapi to return html pages instaed of just json pages
from deepface import DeepFace #imports deep face ai library used for face & emotion detetction, face verification, age and gender prediction
import cv2 #imports opencv cv library for image processing and face detetction
import numpy as np #numpy for numerical operations with images
import shutil #used for copying files ,used to save the uploaded image to your system
from fastapi.templating import Jinja2Templates #imports jinja2templates engine it helps render dynamic html pages
from fastapi.staticfiles import StaticFiles
#app is instance of fastapi
#fastapi() : class constructor call 
#fastapi is a class provided by the fastapi library , when called with () creates instance of it
app = FastAPI() #creates the main Fast api app / starting your web server application

#tell FastAPI to serve files from the static folder whenever a request comes to a URL starting with /static. Call this mounted handler static internally
app.mount("/static", StaticFiles(directory="static"), name="static") # anything that comes from static file is mounted here
templates = Jinja2Templates(directory="templates") #This tells FastAPI that HTML templates are stored in the "templates" folder.

#home route: opening website
#@: used for decorators 
#decorator: is a special function that modifies behaviour of another function without changing its code directly 
#app is usually a fastapi application instance
#.get("/") : this decorator tells FastAPI that the function below it should handle  HTTP GET request
# the "/" part is the path /route . "/" means the root url of the web
@app.get("/", response_class=HTMLResponse) #defines an api GET endpoint, when someone visits: https://localhost:8000/ this function will run
async def home(request : Request): #function to handle home page
        return templates.TemplateResponse("index.html", {"request":request}) #loads and returns html page
    
@app.post("/analyze") #creates a post api endpoint/ post is used when sending data to the server
#asynchronous function meaning it can run without blocking other tasks
#UploafFile = A FastAPI type hint. It represents a file uploaded via an HTTP request.
#(...)ellipsis means required argument 
async def analyze_face(file: UploadFile = File(...)): #defines a function that will run when an image is uploaded
    
    image_path = "temp.jpg" #temporary image path
    
    with open(image_path, "wb") as buffer: #- means open the file for writing in binary mode /wb i.e write binary /- Assigns the opened file object to the variable buffer
        shutil.copyfileobj(file.file, buffer) # copies uploaded image into temp.jpg
    
    #detect and crop face
    img = cv2.imread(image_path)
    
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)    
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )
    
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)
    
    if len(faces) > 0:
        x,y,w,h = faces[0]
        face_img = img[y:y+h, x:x+w]
        cv2.imwrite("face.jpg", face_img)
        analyze_path = "face.jpg"
    else:
        analyze_path = image_path
# This is the AI model prediction step.
# DeepFace will:
# 1.Detect face in image
# 2.Analyze facial expressions
# 3.Predict emotions
    result = DeepFace.analyze(
        img_path=image_path,
        actions=['emotion','age','gender','race'],
        detector_backend="retinaface",
        enforce_detection=True)
    
    if isinstance(result, list):
        result = result[0]
        
        return{
        "emotion" : result["dominant_emotion"],
        "age" : result["age"],
        "gender" : result["dominant_gender"],
        "race" : result["dominant_race"]
    }
