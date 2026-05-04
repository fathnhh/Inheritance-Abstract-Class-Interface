from user import Student, Teacher

def main():
  siswa_andi = Student("Andi Pratama", "andi@sekolah.com", "100200300")
  guru_budi = Teacher("Budi", "budi@sekolah.com", "19800101")
  
  print("Menggunakan method dari parent class:")
  siswa_andi.login()
  guru_budi.login()
  
  siswa_andi.user_info()
  guru_budi.user_info()
  
  print("\nMenggunakan fungsi khusus masing-masing:")
  guru_budi.create_exam_questions()
  
  siswa_andi.do_exam()
  siswa_andi.submit_assignment()
  
  guru_budi.grade_exam("Andi Pratama", 95)
  
  siswa_andi.logout()
  guru_budi.logout()

if __name__ == "__main__":
  main()