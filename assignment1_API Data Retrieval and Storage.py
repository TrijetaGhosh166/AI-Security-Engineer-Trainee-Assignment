import requests
import json
import sqlite3
# # Fetch the data from an external rest api 
# # I use https://openlibrary.org/search.json?q=sql for this task.

response = requests.get(
     url="https://openlibrary.org/search.json?",
     params={"q": "sql", "limit": 50},)
 # Raises an HTTPError for bad responses (4xx or 5xx)
response.raise_for_status()  
 # keep JSON data as python dictionary format
data=response.json()  
 # print(data)
 #print(data.keys())
 # print(f"List of books:{data['docs']}")


 # showing the data in a more readable format
print(json.dumps(data, indent=4))  

database_values=sqlite3.connect("books_authors.db")
cursor=database_values.cursor()
cursor.execute('''
     CREATE TABLE IF NOT EXISTS books_authors (
         ID INTEGER PRIMARY KEY ,
         Title TEXT,
         Author_Name TEXT,
         Publication_Year INTEGER,
         UNIQUE(Title, Author_Name, Publication_Year)
     )
 ''');
 # take the data from the API and insert it into the database
for v in data['docs']:
    title = v.get('title', 'Unknown Title')
    author_name = v.get('author_name', ['Unknown Author'])[0]  
    publication_year = v.get('first_publish_year', None)  

    cursor.execute('''INSERT or IGNORE INTO books_authors (Title, Author_Name, Publication_Year) VALUES (?, ?, ?)''', (title, author_name, publication_year))
    
# #print(title, author_name, publication_year)    
print("Data inserted successfully.")
 # commit database database_valuess.
database_values.commit()    
row=cursor.execute('SELECT * FROM books_authors')
for r in row:
    print(r)

database_values.close()




# # # to see values in the database

# # # print("see database data")
# # # conn = sqlite3.connect("books_authors.db")
# # # cursor = conn.cursor()
# # # row = cursor.execute('SELECT * FROM books_authors')
# # # for r in row:
# # #     print(r)

# # delete all records from the database

# # conn = sqlite3.connect("books_authors.db")
# # cursor = conn.cursor()

# # cursor.execute("DELETE FROM books_authors")
# # conn.commit()

# # cursor.execute("SELECT COUNT(*) FROM books_authors")
# # print(cursor.fetchone())

# # conn.close()







