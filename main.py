import sqlite3
c = sqlite3.connect("AnimalKingdom.db").cursor()

c.execute("CREATE TABLE IF NOT EXISTS Animals (ID INTEGER PRIMARY KEY, Name TEXT, Type TEXT)")
animals = [('Лев','Ссавець'),('Крокодил','Плазун'),('Орел','Птах'),('Морська черепаха','Плазун'),('Мавпа','Ссавець')]
for a in animals: c.execute("INSERT INTO Animals (Name, Type) VALUES (?,?)", a)

c.execute("UPDATE Animals SET Name='Сокіл' WHERE Name='Орел'")

print("Ссавці:", list(c.execute("SELECT * FROM Animals WHERE Type='Ссавець'")))
print("Всі:", list(c.execute("SELECT * FROM Animals")))




