from model.Hospital import Hospital
from model.Doctor import Doctor

class Controller:

    def __init__(self):
        hospital_name = input("Nombre del hospital:   \n")
        self.hospital = Hospital(hospital_name)

        doc_name = input("Nombre del doctor:   \n")
        doc_speciality = input("Especialidad:   \n")
        doc_dni = input("DNI del doctor:   \n")


        # Crear doctores
        self.hospital.add_doctor(Doctor(doc_name, doc_speciality, doc_dni))

    def search_by_dni(self, dni):
        doctor = self.hospital.search_by_dni(dni)
        return doctor
