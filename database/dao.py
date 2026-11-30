from database.DB_connect import DBConnect
from model.banca import Banca
from model.bonifico import Bonifico
from model.collegamento import Collegamento
from model.filiale import Filiale


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    @staticmethod
    def read_all_filiali():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """
                    SELECT * 
                    FROM filiale
                """
        cursor.execute(query)

        result = []
        for row in cursor:
            f = Filiale(**row)
            result.append(f)

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def read_collegamenti():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """
                    SELECT LEAST(id_filiale_origine , id_filiale_destinazione) as filiale_a, GREATEST(id_filiale_origine , id_filiale_destinazione) as filiale_b, SUM(importo) as somma_importi, COUNT(*) as num_bonifici
                    FROM bonifico
                    GROUP BY filiale_a , filiale_b 
                """
        cursor.execute(query)

        result = []
        for row in cursor:
            c =Collegamento(**row)
            result.append(c)

        cursor.close()
        conn.close()
        return result

