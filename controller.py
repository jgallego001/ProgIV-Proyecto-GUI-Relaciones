from model.Hospital import Hospital
from model.Doctor import Doctor

class Controller:
    def __init__(self, hospital_name, doctor_name, speciality, dni):
        # Crear hospital y doctor con datos de la GUI
        self.hospital = Hospital(hospital_name)
        self.hospital.add_doctor(Doctor(doctor_name, speciality, dni))

    def search_by_dni(self, dni):
        doctor = self.hospital.search_by_dni(dni)
        return doctor