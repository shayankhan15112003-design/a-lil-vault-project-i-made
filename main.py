from colorama import Fore
import time
from tkinter import *
import json


with open('personalinfopro.json', 'r') as data:
    database = json.load(data)

logined = False
note = {}
documents = []
notes = []
accounts = []

database ={
    'Accounts': accounts,
    'Documents': documents,
    'Private Notes': notes
}


root = Tk()
root.title('Private Information Menu')
root.geometry('1000x1000')

def matrix(message):
    print(f'\n{Fore.GREEN}{message}')

lbl = Label(text='Menu', height=1, bg="#6F6F7E", fg='white')

def signup():
    User_name = input('Enter user name: ')
    password = input('Create a password: ')

    account = {
        'User Name': User_name,
        'password': password
    }

    accounts.append(account)
    matrix('Account successfully created!')

    time.sleep(1)

def login():
    User_name = input('Enter user name: ')
    password = input('Create a password: ')

    for account in accounts:
        if account['User Name'] == User_name and account['password'] == password:
            matrix('Account successfully logged into!')
            time.sleep(1)
            logined = True

    matrix('Invalid user name or password.')
    time.sleep(1)
    logined = False
    

def create_note():
    if logined:
        note_name = input('Hi! Provide the name you want to name this note: ')
        note_message = input('Note: ')

        note = {
            'Note_Name': note_name,
            'Note': note_message
        }

        notes.append(note)
        matrix(f'Successfully made {note_name}')
        time.sleep(1)
    else:
        matrix('You are not logged in!')

def delete_notes():
    note_name = input('Hi! Provide the name you want to delete: ')
    if logined == True:
        for note in notes:
            if note_name in note['Note_Name']:
                matrix(f'Deleting: {note_name}')
                time.sleep(1)
                notes.remove(note)
                matrix(f'Successfully deleted {note_name}')
                time.sleep(1)
            else:
                matrix(f'{note_name} isnt even in your documents!')
                time.sleep(1)
    else:
        matrix('You are not logged in')

def create_document():
    document_name = input('Hi! Please provide the document name you want to name it: ')
    document_pdf_message = input('Document PDF: ')
    if logined:

        document = {
            'Document_Name': document_name,
            'Document': document_pdf_message
        }

        documents.append(document)
        matrix(f'Successfully created: {document_name}')
        time.sleep(1)
    else:
        matrix('You are not logged in!')
def delete_document():
    document_name = input('Hi There! Please enter the title/name of the document you wanna delete: ')
    if logined:
        for document in documents:
            if document_name in document['Document_Name']:
                documents.remove(document)
                time.sleep(1)
                matrix('Successfully deleted document!')
            else:
                matrix('Bro! That isnt even a document in your documents!')
                time.sleep(1)
    else:
        matrix('You arent even logged in!')

def view_notes():
    for note in notes:
        if notes:
            matrix(f'Name: {note['Note_Name']}\nNote: {note['Note']}')
            time.sleep(1)
        else:
            matrix('Seems like you dont even have any notes!')
            time.sleep(1)    

def view_documents():
    for document in documents:
        if documents:
            matrix(f'Name: {document['Document_Name']}\nPDF Document: {document['Document']}')
            time.sleep(1)
        else:
            matrix('Seems like you dont even have any documents!')
            time.sleep(1)


def save_data():
    with open('personalinfopro.json', 'w') as data:
        json.dump(database, data, indent=4)
    matrix('Saved!')

def exit_pro():
    matrix('Bye! User')
    exit()

btn1 = Button(text='Signup!', command=signup, bg="#00B9B9", fg='black')
btn2 = Button(text='Login', command=login, bg="#00B9B9", fg='black')
btn3 = Button(text='Create a Note!', command=create_note, bg="#00B9B9", fg='black')
btn4 = Button(text='Delete a Note!', command=delete_notes, bg="#00B9B9", fg='black')
btn5 = Button(text='Create a Document', command=create_document, bg="#00B9B9", fg='black')
btn6 = Button(text='Delete a Document', command=delete_document, bg="#00B9B9", fg='black')
btn7 = Button(text='View Notes!', command=view_notes, bg="#00B9B9", fg='black')
btn8 = Button(text='View Documents!', command=view_documents, bg="#00B9B9", fg='black')
btn9 = Button(text='Save Data', command=save_data, bg="#00B9B9", fg='black')
btn10 = Button(text='Exit!', command=exit_pro, bg="#00B9B9", fg='black')

for button in[lbl, btn1, btn2, btn3, btn4, btn5, btn6, btn7, btn8, btn9, btn10]:
    button.pack()

root.mainloop()