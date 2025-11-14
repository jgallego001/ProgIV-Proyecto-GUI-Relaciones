from model.Doctor import Doctor

class Hospital:
    def __init__(self, hospital_name):
        self.hospital_name = hospital_name
        self.doctors_list = []

    def add_doctor(self, new_doctor):
        self.doctors_list.append(new_doctor)

    def search_by_dni(self, dni):
        for doc in self.doctors_list:
            if doc.dni == dni:
                return doc
        return None
