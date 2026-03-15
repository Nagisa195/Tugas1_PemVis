import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, 
    QLineEdit, QVBoxLayout, QHBoxLayout
)
from PySide6.QtCore import Qt

class KonversiSuhu(QWidget):
    def __init__(self):
        super().__init__()
        self.setup_ui()

    def setup_ui(self):
        self.setWindowTitle("Konversi Suhu")
        self.setFixedWidth(400)
        self.setStyleSheet("""
        QWidget {
            background-color: #f1f1f1;
            color: #333333;
        }
    """)

        self.label_header = QLabel("KONVERSI SUHU")
        self.label_header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_header.setStyleSheet("""
            background-color: #3498db;
            color: white;
            font-weight: bold;
            font-size: 16px;
            padding: 15px;
            border-radius: 5px;
        """)

        self.label_instruksi = QLabel("Masukkan Suhu (Celsius):")
        self.label_instruksi.setStyleSheet("font-weight: bold; color: #2c3e50; margin-top: 10px;")
        
        self.input_celsius = QLineEdit()
        self.input_celsius.setStyleSheet("""
            padding: 10px; 
            font-size: 14px; 
            border: 2px solid #27ae60; 
            border-radius: 5px;
            background-color: #e8f5e9;
        """)

        style_button = """
            QPushButton {
                padding: 10px;
                background-color: #3498db;
                color: white;
                font-weight: bold;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
        """
        
        self.btn_fahrenheit = QPushButton("Fahrenheit")
        self.btn_kelvin = QPushButton("Kelvin")
        self.btn_reamur = QPushButton("Reamur")

        self.btn_fahrenheit.setStyleSheet(style_button)
        self.btn_kelvin.setStyleSheet(style_button)
        self.btn_reamur.setStyleSheet(style_button)

        # Connect signals dengan lambda agar ringkas
        self.btn_fahrenheit.clicked.connect(lambda: self.hitung_konversi("F"))
        self.btn_kelvin.clicked.connect(lambda: self.hitung_konversi("K"))
        self.btn_reamur.clicked.connect(lambda: self.hitung_konversi("R"))

        layout_tombol = QHBoxLayout()
        layout_tombol.addWidget(self.btn_fahrenheit)
        layout_tombol.addWidget(self.btn_kelvin)
        layout_tombol.addWidget(self.btn_reamur)

        # Result Section
        self.label_hasil = QLabel("Hasil Konversi:")
        self.label_hasil.setStyleSheet("""
            background-color: #d1e9ff;
            color: #004085;
            border-left: 5px solid #004085;
            padding: 20px;
            border-radius: 5px;
            font-size: 14px;
        """)

        # Main Layout
        layout = QVBoxLayout()
        layout.addWidget(self.label_header)
        layout.addWidget(self.label_instruksi)
        layout.addWidget(self.input_celsius)
        layout.addLayout(layout_tombol)
        layout.addWidget(self.label_hasil)
        self.setLayout(layout)

    def hitung_konversi(self, tipe):
        teks_input = self.input_celsius.text()
        
        try:
            celsius = float(teks_input)
        except ValueError:
            self.label_hasil.setText("Hasil Konversi:\n\nError: Input harus berupa angka!")
            return

        self.label_hasil.setStyleSheet("""
            background-color: #d1e9ff; color: #004085; border-left: 5px solid #004085; 
            padding: 20px; border-radius: 5px; font-size: 14px;
        """)

        if tipe == "F":
            hasil = (celsius * 9/5) + 32
            satuan = "Fahrenheit"
        elif tipe == "K":
            hasil = celsius + 273.15
            satuan = "Kelvin"
        else:
            hasil = celsius * 4/5
            satuan = "Reamur"

        self.label_hasil.setText(f"<b>Hasil Konversi:</b><br><br>{celsius} Celsius = {hasil:.2f} {satuan}")

app = QApplication(sys.argv)
app.setStyle("Fusion")
window = KonversiSuhu()
window.show()
sys.exit(app.exec())