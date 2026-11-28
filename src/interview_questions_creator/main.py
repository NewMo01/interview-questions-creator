
import os
from os.path import join

from fastapi import FastAPI, HTTPException, UploadFile

from interview_questions_creator import helper

app = FastAPI()


@app.get('/')
def hlo():
    return 'Hello mo'


@app.post('/upload')
async def upload(file:UploadFile):

    if file.content_type != 'application/pdf':
        raise HTTPException(status_code=400,detail='only pdf is allowed')

    os.makedirs('uploads',exist_ok=True)
    os.makedirs('outputs',exist_ok=True)
    path = join('uploads',file.filename)

    with open(path,'wb') as buffer:
        buffer.write(await file.read())

    try:
        generate(path)
    except Exception as e:
        raise HTTPException(status_code=500,detail=str(e))

    return "Done output at: outputs/result.txt"


def generate(path):

    docs = helper.load(path)
    
    context = helper.create_context(docs)
    
    questions = helper.get_questions(context)

    store = helper.create_vectorstore(docs)
    
    helper.create_answers_and_save_txt(store,questions,'outputs/result.txt')