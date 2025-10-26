from ..extensions import db

class Employee(db.Model):
    __tablename__ = "employee"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100),nullable=False)
    salary=db.Column(db.Float,nullable=False)
    department=db.Column(db.String(100))
    location=db.Column(db.String(100))

    def to_dict(self):
        print("3333333333333333333")
        return {
            "id":self.id,
            "name":self.name,
            "salary":self.salary,
            "department":self.department,
            "location":self.location
        }