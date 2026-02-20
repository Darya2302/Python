import json


class DataLoader:
    def __init__(self, db):
        self.db = db

    def create_tables(self):
        self.db.execute_nonquery("""
            CREATE TABLE IF NOT EXISTS rooms (
                id INT PRIMARY KEY,
                name VARCHAR(100) NOT NULL
            );
        """)

        self.db.execute_nonquery("""
            CREATE TABLE IF NOT EXISTS students (
                id INT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                birthday DATE NOT NULL,
                sex CHAR(1) NOT NULL,
                room_id INT NOT NULL,
                FOREIGN KEY (room_id) REFERENCES rooms(id)
            );
        """)

    def load_json(self, path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)

    def insert_rooms(self, rooms):
        for r in rooms:
            self.db.execute_nonquery(
                "INSERT INTO rooms (id, name) VALUES (%s, %s)",
                (r["id"], r["name"])
            )

    def insert_students(self, students):
        for s in students:
            self.db.execute_nonquery(
                """
                INSERT INTO students (id, name, birthday, sex, room_id)
                VALUES (%s, %s, %s, %s, %s)
                """,
                (s["id"], s["name"], s["birthday"], s["sex"], s["room"])
            )

    def load(self, rooms_path, students_path):
        self.db.execute_nonquery("DELETE FROM students;") 
        self.db.execute_nonquery("DELETE FROM rooms;")
        
        self.create_tables()
        self.insert_rooms(self.load_json("rooms.json"))
        self.insert_students(self.load_json("students.json"))
