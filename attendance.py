import cv2
import numpy as np
import face_recognition
import os
from datetime import datetime

## load known faces and encode known faces

path='known_faces'
images=[]
classNames=[]
myList=os.listdir(path)

print("laoding known faces")

## loop through all the images files in the folder

for cl in myList:
    curImg=cv2.imread(f'{path}/{cl}')
    images.append(curImg)
    # get the name of person from the filename
    classNames.append(os.path.splitext(cl)[0])

def findEncoding(images):
    """encodes the list of images"""
    encoded_list=[]
    for img in images:
        #convert the images from BGR to RGB(face_recog)
        img=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
        # find the face encoding

        encode=face_recognition.face_encodings(img)[0]
        encoded_list.append(encode)
    return encoded_list

known_face_encoding=findEncoding(images)
print(f'found{len(known_face_encoding)} known faces. Encoding complete')


## attendance logginf function

def attend(name):
    '''marks attendance in csv files'''

    with open('Attendance.csv','a+') as f:
        f.seek(0) 
        mydatalist=f.readlines()
        nameList=[]
        for line in mydatalist:
            entry=line.split(',')
            nameList.append(entry[0])

        # if the name is not already in today's list, add it

        if name not in nameList:
            now=datetime.now()
            dtString=now.strftime('%H:%M:%S')
            f.write(f'\n{name},{dtString}')
        
    
