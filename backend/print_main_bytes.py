b = open('main.py','rb').read()
print(repr(b[:400]))
print('\n---\n')
print(b.decode('utf-8'))
