class User:
  def __init__(self, nama, email):
    self. nama = nama
    self.email = email
  
  def login(self):
    print(f"{self.nama} berhasil masuk ke sistem")
  
  def logout(self):
    print(f"{self.nama} telah keluar dari sistem")
  
  def user_info(self):
    print(f"===Informasi Akun===")
    print(f"Nama: {self.nama} | Email: {self.email}")

class Student(User):
  def __init__(self, nama, email, nisn):
    super().__init__(nama, email)
    self.nisn = nisn
  
  def do_exam(self):
    print(f"Siswa {self.nama} dengan NISN {self.nisn} sedang mengerjakan ujian")
  
  def submit_assignment(self):
    print(f"Siswa {self.nama} dengan NISN {self.nisn} telah mengumpulkan tugas")

class Teacher(User):
  def __init__(self, nama, email, nip):
    super().__init__(nama, email)
    self.nip = nip
  
  def create_exam_questions(self):
    print(f"Pak/Bu {self.nama} dengan NIP {self.nip} sedang menyusun soal ujian baru")
  
  def grade_exam(self, nama_siswa, nilai):
    print(f"Pak/Bu {self.nama} dengan NIP {self.nip} memberikan nilai {nilai} kepada {nama_siswa}")