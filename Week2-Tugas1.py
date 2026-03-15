import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, 
    QLineEdit, QVBoxLayout, QHBoxLayout, QComboBox
)
from PySide6.QtCore import Qt

class Biodata(QWidget):
    def __init__(self):
        super().__init__()
        self.setup_ui()

    def setup_ui(self):
        self.setWindowTitle("Form Biodata Mahasiswa")
        self.setFixedWidth(450)
        
        self.setStyleSheet("""
        QWidget {
            background-color: #f1f1f1;
            color: #333333;
        }
    """)
        
        style_label = "font-weight: bold; color: #2c3e50;"
        
        style_input = """
            padding: 10px; 
            font-size: 14px; 
            border: 2px solid #27ae60; 
            border-radius: 8px;
            background-color: #e8f5e9;
        """

        self.label_nama = QLabel("Nama Lengkap:")
        self.label_nama.setStyleSheet(style_label)
        self.input_nama = QLineEdit()
        self.input_nama.setStyleSheet(style_input)

        self.label_nim = QLabel("NIM:")
        self.label_nim.setStyleSheet(style_label)
        self.input_nim = QLineEdit()
        self.input_nim.setStyleSheet(style_input)

        self.label_kelas = QLabel("Kelas:")
        self.label_kelas.setStyleSheet(style_label)
        self.input_kelas = QLineEdit()
        self.input_kelas.setStyleSheet(style_input)

        self.label_gender = QLabel("Jenis Kelamin:")
        self.label_gender.setStyleSheet(style_label)
        self.pilih_gender = QComboBox()
        self.pilih_gender.addItems(["Laki-laki", "Perempuan"])
        self.pilih_gender.setStyleSheet("padding: 10px; border: 1px solid #bdc3c7; border-radius: 8px;")

        self.tombol_tampilkan = QPushButton("Tampilkan")
        self.tombol_tampilkan.setStyleSheet("""
            padding: 12px;
            background-color: #3498db;
            color: white;
            font-weight: bold;
            border-radius: 5px;
        """)
        self.tombol_tampilkan.clicked.connect(self.tampilkan_data)

        self.tombol_reset = QPushButton("Reset")
        self.tombol_reset.setStyleSheet("""
            padding: 12px;
            font-size: 14px;
            background-color: #95a5a6;
            color: white;
            border: none;
            border-radius: 5px;
        """)
        self.tombol_reset.clicked.connect(self.reset)

        layout_tombol = QHBoxLayout()
        layout_tombol.addWidget(self.tombol_tampilkan)
        layout_tombol.addWidget(self.tombol_reset)

        self.label_hasil = QLabel("DATA BIODATA")
        self.label_hasil.setStyleSheet("""
            background-color: #d4edda;
            color: #155724;
            border-left: 5px solid #28a745;
            padding: 15px;
            border-radius: 5px;
        """)

        layout = QVBoxLayout()
        layout.addWidget(self.label_nama)
        layout.addWidget(self.input_nama)
        layout.addWidget(self.label_nim)
        layout.addWidget(self.input_nim)
        layout.addWidget(self.label_kelas)
        layout.addWidget(self.input_kelas)
        layout.addWidget(self.label_gender)
        layout.addWidget(self.pilih_gender)
        layout.addLayout(layout_tombol)
        layout.addWidget(self.label_hasil)
        
        self.setLayout(layout)

    def tampilkan_data(self):
        nama = self.input_nama.text()
        nim = self.input_nim.text()
        kelas = self.input_kelas.text()
        gender = self.pilih_gender.currentText()
        
        if not nama or not nim or not kelas:
            self.label_hasil.setText("PERINGATAN: Mohon isi semua data!")
            return
        else:
            self.label_hasil.setText(f"DATA BIODATA\n\nNama: {nama}\nNIM: {nim}\nKelas: {kelas}\nGender: {gender}")

    def reset(self):
        self.input_nama.clear()
        self.input_nim.clear()
        self.input_kelas.clear()
        self.pilih_gender.setCurrentIndex(0)
        self.label_hasil.setText("DATA BIODATA")

app = QApplication(sys.argv)
window = Biodata()
window.show()
sys.exit(app.exec())