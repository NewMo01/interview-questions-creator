
import os

from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_core.output_parsers import NumberedListOutputParser, StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableLambda, RunnablePassthrough
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from transformers import AutoTokenizer

import interview_questions_creator.prompt as prompts

_MAX_OUTPUT = 0
_MAX_CONTEXT = 2000
_HUGGING_FACE_MODEL = "Qwen/Qwen2.5-3B-Instruct"
_MODEL = 'qwen2.5:3b'
_EMBEDDING_MODEL = 'nomic-embed-text:latest'


_tokenizer = AutoTokenizer.from_pretrained(_HUGGING_FACE_MODEL)
_embeddings = OllamaEmbeddings(model=_EMBEDDING_MODEL)
_llm_ques = ChatOllama(model=_MODEL,temperature=0.6)
_llm_ans = ChatOllama(model=_MODEL,temperature=0.1)

def load(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f'File is not exist at {path}')
    
    loader = PyPDFLoader(path)
    return loader.load()


def create_context(docs):
    return ' '.join([doc.page_content for doc in docs])

def _check_tokens(txt):
    length = len(_tokenizer.encode(txt))
    return length, (length+_MAX_OUTPUT)<=_MAX_CONTEXT

def get_questions(context):
    length, isvalid = _check_tokens(context)
    print(f'LENGTH: {length} ---- is vaild: {isvalid}')

    if not isvalid:
        raise ValueError('File is too long')

    prompt = PromptTemplate(template= prompts.questions_prompt,input_variables=['context'])
    refine_prompt = PromptTemplate(template= prompts.refine_prompt, input_variables=['existing_questions','context'])

    chain = prompt | _llm_ques | {'existing_questions':RunnablePassthrough(), 'context':lambda x:context} | refine_prompt | _llm_ques | NumberedListOutputParser()

    questions = chain.invoke(context)
    return questions


def create_vectorstore(docs):
    spliter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap = 150)
    chunks = spliter.split_documents(docs)

    return FAISS.from_documents(chunks,_embeddings)


def create_answers_and_save_txt(store:FAISS,questions:list,output_file:str):
    retriever = store.as_retriever(search_kwargs={"k": 3})

    prompt = PromptTemplate(template=prompts.answers_prompt,input_variables=['context','question'])

    format_docs = RunnableLambda(lambda docs: "\n\n".join(doc.page_content for doc in docs))

    chain = {'question':RunnablePassthrough(),'context':RunnablePassthrough()|retriever|format_docs} | prompt | _llm_ans | StrOutputParser()

    f = open(output_file,'w',encoding='utf-8')

    f.write('----- Questions + Answers --------\n\n')
    for question in questions:
        f.write(f'question:\n{question}')
        res = chain.invoke(question)
        f.write(f'\nanswer:\n{res}')

        f.write('\n\n')

    f.close()