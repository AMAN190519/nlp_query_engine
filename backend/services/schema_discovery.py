import sqlite3

class SchemaDiscovery:
    def analyze_database(self, connection_string: str) -> dict:
        """
        Connect to SQLite database and return schema:
        tables -> columns and relationships
        """
        schema = {}
        try:
            # SQLite connection
            conn = sqlite3.connect(connection_string.replace("sqlite:///", ""))
            cursor = conn.cursor()
            
            # Get all table names
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
            tables = cursor.fetchall()
            
            for table_tuple in tables:
                table_name = table_tuple[0]
                cursor.execute(f"PRAGMA table_info({table_name})")
                columns = [col[1] for col in cursor.fetchall()]
                schema[table_name] = {
                    "columns": columns,
                    "relationships": []  # can add FK detection later
                }
            
            conn.close()
            return schema
        except Exception as e:
            print("Error:", e)
            return {}