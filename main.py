import sys
import os
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox, QTableWidgetItem
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
from hospital_gui import Ui_MainWindow
from controller import Controller

class HospitalApp(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # Cargar la interfaz
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        
        # Aplicar estilos
        self.apply_styles()
        
        # Inicializar variables
        self.controller = None
        self.hospital_created = False
        
        # Configurar tabla
        self.setup_table()
        
        # Conectar eventos
        self.connect_signals()
        
        # Configurar ventana
        self.setWindowTitle("Sistema Hospitalario - POO")
        
    def apply_styles(self):
        """Aplicar estilos modernos a toda la interfaz"""
        
        # ESTILO GENERAL DE LA APLICACIÓN
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f0f8ff;
            }
            QGroupBox {
                font-weight: bold;
                font-size: 14px;
                color: #2c3e50;
                border: 2px solid #3498db;
                border-radius: 10px;
                margin-top: 10px;
                padding-top: 10px;
                background-color: #ffffff;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
                color: #2980b9;
            }
            QLabel {
                font-weight: bold;
                color: #2c3e50;
                font-size: 12px;
            }
            QLineEdit {
                border: 2px solid #bdc3c7;
                border-radius: 8px;
                padding: 8px;
                font-size: 12px;
                background-color: #ffffff;
                color: #2c3e50;
                selection-background-color: #3498db;
            }
            QLineEdit:focus {
                border-color: #3498db;
                background-color: #ecf0f1;
                color: #2c3e50;
            }
            QLineEdit::placeholder {
                color: #7f8c8d;
                font-style: italic;
            }
            QPushButton {
                background-color: #3498db;
                border: none;
                border-radius: 8px;
                color: white;
                font-weight: bold;
                padding: 10px 15px;
                font-size: 12px;
                min-width: 120px;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
            QPushButton:pressed {
                background-color: #21618c;
            }
            QPushButton:disabled {
                background-color: #bdc3c7;
                color: #7f8c8d;
            }
            QTableWidget {
                background-color: white;
                alternate-background-color: #f8f9fa;
                selection-background-color: #3498db;
                border: 1px solid #bdc3c7;
                border-radius: 8px;
                gridline-color: #ecf0f1;
            }
            QTableWidget::item {
                padding: 8px;
                border-bottom: 1px solid #ecf0f1;
                color: #2c3e50;
            }
            QHeaderView::section {
                background-color: #3498db;
                color: white;
                font-weight: bold;
                padding: 8px;
                border: none;
            }
            QStatusBar {
                background-color: #2c3e50;
                color: white;
            }
            
            /* ESTILOS PARA MENSAJES EMERGENTES */
            QMessageBox {
                background-color: #2c3e50;
            }
            QMessageBox QLabel {
                color: white;
                font-size: 14px;
                font-weight: bold;
            }
            QMessageBox QPushButton {
                background-color: #3498db;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 8px 15px;
                font-weight: bold;
                min-width: 80px;
            }
            QMessageBox QPushButton:hover {
                background-color: #2980b9;
            }
        """)
        
        # ESTILOS ESPECÍFICOS PARA BOTONES IMPORTANTES
        self.ui.pushButton.setStyleSheet("""
            QPushButton {
                background-color: #27ae60;
                font-size: 13px;
                min-width: 150px;
                color: white;
            }
            QPushButton:hover {
                background-color: #219653;
            }
            QPushButton:pressed {
                background-color: #1e8449;
            }
        """)  # Botón Registrar - Verde
        
        self.ui.pushButton_2.setStyleSheet("""
            QPushButton {
                background-color: #e74c3c;
                font-size: 13px;
                color: white;
            }
            QPushButton:hover {
                background-color: #c0392b;
            }
            QPushButton:pressed {
                background-color: #a93226;
            }
        """)  # Botón Buscar - Rojo
        
        # MEJORAR FUENTES
        font = QFont("Segoe UI", 10)
        self.setFont(font)
        
        # CONFIGURAR PLACEHOLDER TEXTS
        self.ui.lineEdit_4.setPlaceholderText("Ingrese nombre del hospital...")
        self.ui.lineEdit_2.setPlaceholderText("Ingrese nombre del doctor...")
        self.ui.lineEdit_3.setPlaceholderText("Ingrese especialidad médica...")
        self.ui.lineEdit.setPlaceholderText("Ingrese DNI del doctor...")
        self.ui.lineEdit_5.setPlaceholderText("Ingrese DNI a buscar...")
        
    def setup_table(self):
        """Configurar la tabla de resultados para que todo sea visible"""
        # Definir columnas SIN EMOJIS
        self.ui.tableWidget.setColumnCount(4)
        headers = ["Hospital", "Doctor", "Especialidad", "DNI"]
        self.ui.tableWidget.setHorizontalHeaderLabels(headers)
        
        # Configurar la tabla para que no haya barra de desplazamiento horizontal
        self.ui.tableWidget.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        
        # Mejorar el tamaño de las filas
        self.ui.tableWidget.verticalHeader().setDefaultSectionSize(40)
        self.ui.tableWidget.setAlternatingRowColors(True)
        
        # Configurar anchos de columna iniciales
        self.adjust_table_columns()
        
    def connect_signals(self):
        """Conectar botones a sus funciones"""
        self.ui.pushButton.clicked.connect(self.register_hospital_doctor)
        self.ui.pushButton_2.clicked.connect(self.search_doctor)
        
    def register_hospital_doctor(self):
        """Función para registrar hospital y doctor"""
        try:
            # Obtener datos de la interfaz
            hospital_name = self.ui.lineEdit_4.text().strip()
            doctor_name = self.ui.lineEdit_2.text().strip()
            speciality = self.ui.lineEdit_3.text().strip()
            dni = self.ui.lineEdit.text().strip()
            
            # Validar campos
            if not all([hospital_name, doctor_name, speciality, dni]):
                self.show_custom_message("Error", "Todos los campos son obligatorios", "warning")
                return
            
            # Validar que el DNI sea numérico
            if not dni.isdigit():
                self.show_custom_message("Error", "El DNI debe contener solo números", "warning")
                return
            
            # Crear controlador con los datos
            self.controller = Controller(hospital_name, doctor_name, speciality, dni)
            self.hospital_created = True
            
            # Mensaje de éxito con estilo personalizado
            self.show_custom_message("Registro Exitoso", 
                                   "Hospital y doctor registrados correctamente", 
                                   "info")
            
            # Limpiar campos después de registrar
            self.clear_registration_fields()
            
        except Exception as e:
            self.show_custom_message("Error", f"Error al registrar: {str(e)}", "critical")
    
    def search_doctor(self):
        """Función para buscar doctor por DNI - SIN VENTANA EMERGENTE"""
        try:
            if not self.hospital_created:
                self.show_custom_message("Advertencia", 
                                       "Primero debe registrar un hospital y doctor", 
                                       "warning")
                return
                
            dni = self.ui.lineEdit_5.text().strip()
            
            if not dni:
                self.show_custom_message("Error", "Ingrese un DNI para buscar", "warning")
                return
            
            # Validar que el DNI sea numérico
            if not dni.isdigit():
                self.show_custom_message("Error", "El DNI debe contener solo números", "warning")
                return
            
            # Buscar usando el controlador
            doctor = self.controller.search_by_dni(dni)
            
            if doctor:
                self.display_doctor_info(doctor)
                # NO mostramos ventana emergente, el cambio se refleja directamente en la tabla
            else:
                # Solo mostramos mensaje si no encuentra
                self.show_custom_message("Resultado", "No se encontró doctor con ese DNI", "info")
                self.clear_table()
                
        except Exception as e:
            self.show_custom_message("Error", f"Error en búsqueda: {str(e)}", "critical")
    
    def show_custom_message(self, title, message, msg_type):
        """Mostrar mensajes personalizados con mejor estilo"""
        msg = QMessageBox()
        msg.setWindowTitle(title)
        msg.setText(message)
        
        # Configurar estilo oscuro para mejor contraste
        msg.setStyleSheet("""
            QMessageBox {
                background-color: #2c3e50;
                color: white;
            }
            QMessageBox QLabel {
                color: white;
                font-size: 14px;
                font-weight: bold;
            }
            QMessageBox QPushButton {
                background-color: #3498db;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 8px 15px;
                font-weight: bold;
                min-width: 80px;
            }
            QMessageBox QPushButton:hover {
                background-color: #2980b9;
            }
        """)
        
        if msg_type == "info":
            msg.setIcon(QMessageBox.Information)
        elif msg_type == "warning":
            msg.setIcon(QMessageBox.Warning)
        elif msg_type == "critical":
            msg.setIcon(QMessageBox.Critical)
        else:
            msg.setIcon(QMessageBox.Information)
            
        msg.exec_()
    
    def display_doctor_info(self, doctor):
        """Mostrar información en la tabla - SIN EMOJIS"""
        # Limpiar tabla
        self.ui.tableWidget.setRowCount(0)
        
        # Agregar nueva fila
        row_position = self.ui.tableWidget.rowCount()
        self.ui.tableWidget.insertRow(row_position)
        
        # Llenar con datos SIN EMOJIS
        hospital_item = QTableWidgetItem(f"{self.controller.hospital.hospital_name}")
        doctor_item = QTableWidgetItem(f"{doctor.doctor_name}")
        speciality_item = QTableWidgetItem(f"{doctor.speciality}")
        dni_item = QTableWidgetItem(f"{doctor.dni}")
        
        # Centrar el contenido
        for item in [hospital_item, doctor_item, speciality_item, dni_item]:
            item.setTextAlignment(Qt.AlignCenter)
        
        self.ui.tableWidget.setItem(row_position, 0, hospital_item)
        self.ui.tableWidget.setItem(row_position, 1, doctor_item)
        self.ui.tableWidget.setItem(row_position, 2, speciality_item)
        self.ui.tableWidget.setItem(row_position, 3, dni_item)
        
        # Ajustar columnas de la tabla
        self.adjust_table_columns()
        
        # Limpiar campo de búsqueda después de encontrar
        self.ui.lineEdit_5.clear()
    
    def adjust_table_columns(self):
        """Ajustar dinámicamente las columnas para mejor visualización"""
        # Obtener el ancho total disponible de la tabla
        table_width = self.ui.tableWidget.width()
        
        if table_width > 0:  # Solo ajustar si la tabla tiene ancho
            # Distribuir proporcionalmente
            self.ui.tableWidget.setColumnWidth(0, int(table_width * 0.35))
            self.ui.tableWidget.setColumnWidth(1, int(table_width * 0.30))
            self.ui.tableWidget.setColumnWidth(2, int(table_width * 0.20))
            self.ui.tableWidget.setColumnWidth(3, int(table_width * 0.15))
    
    def clear_table(self):
        """Limpiar la tabla"""
        self.ui.tableWidget.setRowCount(0)
        
    def clear_registration_fields(self):
        """Limpiar campos del formulario de registro"""
        self.ui.lineEdit_4.clear()
        self.ui.lineEdit_2.clear()
        self.ui.lineEdit_3.clear()
        self.ui.lineEdit.clear()
    
    def resizeEvent(self, event):
        """Redimensionar solo la tabla cuando cambie el tamaño de la ventana"""
        super().resizeEvent(event)
        # Solo ajustar las columnas de la tabla
        self.adjust_table_columns()

def main():
    app = QApplication(sys.argv)
    
    # Establecer estilo general de la aplicación
    app.setStyle('Fusion')
    
    window = HospitalApp()
    window.show()
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()