book={
    'title':'Harry Potter',
    'author':'J.K. Rowling',
    'price':2000
}
book['price']=2005.78
book['publisher']='No idea'
print(book['author'])
for i in book:
    print(f"{i} : {book[i]}")
print('edition' in book)
print(book.get('invest','Not Available'))
print(book.get('invest'))
