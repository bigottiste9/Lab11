from database.DB_connect import DBConnect
import mysql.connector

class DAO:
    @staticmethod
    def get_tratte(year):
        #restituisce tutte le tratte inaugurate fino all'anno indicato,
        #insieme alle informazioni delle due stazioni collegate
        conn = DBConnect.get_connection()
        if conn is None:
            return []
        cursor = None
        try:
            cursor = conn.cursor()
            query = """
                SELECT
                    s1.id, s1.nome, s1.localita, s1.altitudine, s1.binari, s1.attiva,
                    s2.id, s2.nome, s2.localita, s2.altitudine, s2.binari, s2.attiva
                FROM tratta t
                JOIN stazione s1 ON t.id_stazione1 = s1.id
                JOIN stazione s2 ON t.id_stazione2 = s2.id
                WHERE t.anno <= %s
            """
            cursor.execute(query, (year,))
            result = cursor.fetchall()
            return result
        except mysql.connector.Error as e:
            print(f"Errore durante la query: {e}")
            return []
        finally :
            if cursor is not None:
                cursor.close()
            conn.close()



