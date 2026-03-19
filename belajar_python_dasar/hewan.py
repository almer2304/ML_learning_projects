class Mahasiswa:
    def __init__(self, nama, umur, jurusan):
        self.nama = nama
        self.umur = umur
        self.jurusan = jurusan

    def data_siwa(self):
        print(f"Data: {self.nama}, {self.umur}, {self.jurusan}") 
    
almer = Mahasiswa("alm")