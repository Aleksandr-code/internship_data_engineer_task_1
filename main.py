import re
import db

with open('data/task1_d.json', 'r', encoding='utf-8') as file:
    data = file.read()

books = re.findall(r'\{[^}]*\}', data)

def parse_invalid_data_to_dict(s):

    matches = re.findall(r':([a-zA-Z_]+)=>(\w+|\"[^\"]*\")', s)

    parsed_dict = {}
    for key, value in matches:
        value = value.strip('"')
        parsed_dict[key] = value

    return parsed_dict

valid_books = [parse_invalid_data_to_dict(s) for s in books]

connector = db.connect_database()

db.insert_books(connector, valid_books)

