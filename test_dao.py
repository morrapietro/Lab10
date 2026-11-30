from database.dao import DAO

filiali = DAO.read_all_filiali()

for filiale in filiali:
    print(filiale)

collegamenti = DAO.read_collegamenti()

for collegamento in collegamenti:
    print(collegamento)