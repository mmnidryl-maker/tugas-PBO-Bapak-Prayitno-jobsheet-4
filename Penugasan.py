class Mahasiswa:
    def __init__(self, nama, nim, ipk):
        self.nama = nama
        self.nim = nim
        self.ipk = ipk
    def tampilkan_info(self):
        print(f"Nama : {self.nama}")
        print(f"NIM : {self.nim}")
        print(f"IPK : {self.ipk}")
        print(f"Predikat : {self.hitung_predikat()}")
    def hitung_predikat(self):
        if self.ipk >= 3.5:
            return("Dengan Pujian")
        elif self.ipk >= 3.0:
            return("sangat memuaskan")
        elif self.ipk >=2.5:
            return("memuaskan")
        else:
            return("cukup")

class MahasiswaSarjana(Mahasiswa):
    def __init__(self, nama, nim, ipk, semester, sks_lulus):
        super().__init__(nama, nim, ipk)
        self.semester = semester
        self.sks_lulus = sks_lulus
    def tampilkan_info(self):
        super().tampilkan_info()
        print(f"Semester : {self.semester}")
        print(f"SKS Lulus : {self.sks_lulus}")

class MahasiswaMagister(Mahasiswa):
    def __init__(self, nama, nim, ipk, judul_tesis, nama_pembimbing):
        super().__init__(nama, nim, ipk)
        self.judul_tesis = judul_tesis
        self.nama_pembimbing = nama_pembimbing
    def tampilkan_info(self):
        super().tampilkan_info()
        print(f"Judul Tesis : {self.judul_tesis}")
        print(f"Pembimbing : {self.nama_pembimbing}")
    def hitung_predikat(self):
        if self.ipk >= 3.5:
            return("Omaygat, beri hormat pada harapan orang tua")
        elif self.ipk >= 3.0:
            return("nice boy ")
        elif self.ipk >=2.5:
            return("ini masih minimal boy")
        else:
            return("waduh kurang banget ini boy")

if __name__== "__main__":
    mhs_biasa = Mahasiswa("Darryll", "4.33.25.1.07", 3.80)
    print("--- INFO MAHASISWA ---")
    mhs_biasa.tampilkan_info()
    print("-" * 25)

    mhs_s1 = MahasiswaSarjana("Nauval", "4.33.25.1.08", 3.9, 2, 40)
    print("--- INFO MAHASISWA SARJANA ---")
    mhs_s1.tampilkan_info()
    print("-" * 25)

    mhs_s2 = MahasiswaMagister("Marchiand", "4.33.25.1.09", 3.9, "Analisis Stuxnet", "Ir. Prayitno, S.ST., M.T., Ph.D")
    print("--- INFO MAHASISWA MAGISTER ---")
    mhs_s2.tampilkan_info()
    print("-" * 25)