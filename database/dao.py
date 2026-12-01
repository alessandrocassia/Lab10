from database.DB_connect import DBConnect
from model.filiale import Filiale
from model.collegamento import Collegamento


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def get_all_filiali():
        result = []
        cnx = DBConnect.get_connection()
        if cnx is None:
            print("Connessione al database fallita")
            return result

        cursor = cnx.cursor(dictionary=True)
        query = """SELECT id, codice, nome, citta, provincia, latitudine, longitudine
                       FROM filiale"""
        cursor.execute(query)
        for row in cursor:
            result.append(Filiale(**row))

        cursor.close()
        cnx.close()
        return result

    @staticmethod
    def get_all_collegamenti() -> list[Collegamento]:
        result = []
        cnx = DBConnect.get_connection()
        if cnx is None:
            print("Connessione al database fallita")
            return result

        cursor = cnx.cursor(dictionary=True)
        query = """SELECT LEAST(b.id_filiale_origine, b.id_filiale_destinazione)    AS id_filiale_1,
                              GREATEST(b.id_filiale_origine, b.id_filiale_destinazione) AS id_filiale_2,
                              SUM(b.importo) AS importo_totale,
                              COUNT(*)       AS num_bonifici
                       FROM bonifico b
                       GROUP BY id_filiale_1, id_filiale_2"""
        cursor.execute(query)
        for row in cursor:
            result.append(Collegamento(**row))

        cursor.close()
        cnx.close()
        return result