class Analytics:
    def __init__(self, db):
        self.db = db

    def students_per_room(self):
        return self.db.execute("""
            SELECT rooms.id, rooms.name, COUNT(students.id) AS student_count
            FROM rooms
            LEFT JOIN students ON rooms.id = students.room_id
            GROUP BY rooms.id;
        """)

    def rooms_min_avg_age(self):
        return self.db.execute("""
            SELECT rooms.id, rooms.name, AVG(TIMESTAMPDIFF(YEAR, students.birthday, CURDATE())) AS avg_age
            FROM rooms
            JOIN students ON rooms.id = students.room_id
            GROUP BY rooms.id
            ORDER BY avg_age
            LIMIT 5;
        """)

    def rooms_max_age_diff(self):
        return self.db.execute("""
            SELECT rooms.id, rooms.name,
                   MAX(TIMESTAMPDIFF(YEAR, students.birthday, CURDATE())) -
                   MIN(TIMESTAMPDIFF(YEAR, students.birthday, CURDATE())) AS age_diff
            FROM rooms
            JOIN students ON rooms.id = students.room_id
            GROUP BY rooms.id
            ORDER BY age_diff DESC
            LIMIT 5;
        """)

    def rooms_mixed_sex(self):
        return self.db.execute("""
            SELECT rooms.id, rooms.name
            FROM rooms
            JOIN students ON rooms.id = students.room_id
            GROUP BY rooms.id
            HAVING COUNT(DISTINCT sex) > 1;
        """)

    def index_sql(self):
        return """
        ALTER TABLE students
            ADD INDEX idx_students_room_id (room_id),
            ADD INDEX idx_students_birthday (birthday),
            ADD INDEX idx_students_room_sex (room_id, sex);
        """
