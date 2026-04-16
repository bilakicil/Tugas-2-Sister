import tkinter as tk
from tkinter import ttk
import random
import time

class DistribusiSimulasiApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulasi Model Komunikasi: Req-Res vs Pub-Sub")
        self.root.geometry("900x650")
        
        # variabel inisialisai
        self.is_running = False
        self.suhu_sekarang = 25
        self.status_cuaca = "Panas"
        
        # metrik perbandingan
        self.rr_pesan_sukses = 0
        self.ps_pesan_sukses = 0
        self.waktu_mulai = 0
        
        self.setup_ui()

    def setup_ui(self):
        # param simulasi dan data suhu
        left_frame = tk.Frame(self.root, width=250, bg="#f0f0f0", padx=10, pady=10)
        left_frame.pack(side=tk.LEFT, fill=tk.Y)

        tk.Label(left_frame, text="Pengaturan Simulasi", font=("Arial", 14, "bold"), bg="#f0f0f0").pack(pady=10)
        tk.Label(left_frame, text="Info: Suhu diacak tiap 2 detik.\n> 30 = Panas\n<= 30 = Hujan", bg="#f0f0f0", justify="left").pack(anchor="w", pady=10)

        # informasi suhu Cuaca 
        self.lbl_suhu_global = tk.Label(left_frame, text="Suhu Global: -- °C\nStatus: --", font=("Arial", 12, "bold"), bg="#e0e0e0", pady=10)
    

        # input user untuk laensi
        tk.Label(left_frame, text="Latensi Jaringan (ms):", bg="#f0f0f0").pack(anchor="w", pady=(10, 0))
        self.latensi_var = tk.IntVar(value=200) # Default latensi 200ms
        tk.Entry(left_frame, textvariable=self.latensi_var).pack(fill=tk.X, pady=5)


        self.btn_mulai = tk.Button(left_frame, text="Mulai Simulasi", bg="green", fg="white", font=("Arial", 12), command=self.toggle_simulasi)
        self.btn_mulai.pack(fill=tk.X, pady=20)

        self.lbl_suhu_global.pack(fill=tk.X, pady=10)

        # simulasi 2 model
        right_frame = tk.Frame(self.root, bg="white", padx=10, pady=10)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        # canvas Request - Response
        tk.Label(right_frame, text="1. Model Request-Response", font=("Arial", 12, "bold"), bg="white").pack(anchor="w")
        self.canvas_rr = tk.Canvas(right_frame, height=120, bg="#e8f4f8")
        self.canvas_rr.pack(fill=tk.X, pady=5)
        self.draw_req_res_nodes()

        # canvas Publish - Subscribe
        tk.Label(right_frame, text="2. Model Publish-Subscribe", font=("Arial", 12, "bold"), bg="white").pack(anchor="w", pady=(15,0))
        self.canvas_ps = tk.Canvas(right_frame, height=120, bg="#e8f8eb")
        self.canvas_ps.pack(fill=tk.X, pady=5)
        self.draw_pub_sub_nodes()

        # tabel metrik
        tk.Label(right_frame, text="Perbandingan Kinerja", font=("Arial", 12, "bold"), bg="white").pack(anchor="w", pady=(15,5))
        
        columns = ("Model", "Latensi (ms)", "Total Pesan", "Throughput (Pesan/dtk)")
        self.tabel_metrik = ttk.Treeview(right_frame, columns=columns, show="headings", height=4)
        for col in columns:
            self.tabel_metrik.heading(col, text=col)
            self.tabel_metrik.column(col, anchor="center")
        self.tabel_metrik.pack(fill=tk.X)
        
        # data awal
        self.tabel_metrik.insert("", "end", iid="rr", values=("Request-Response", self.latensi_var.get(), 0, "0.00"))
        self.tabel_metrik.insert("", "end", iid="ps", values=("Publish-Subscribe", self.latensi_var.get(), 0, "0.00"))

    # fungsi gamabr node req-res
    def draw_req_res_nodes(self):
        # client (HP)
        self.canvas_rr.create_rectangle(50, 20, 150, 100, fill="lightblue", outline="black")
        self.canvas_rr.create_text(100, 40, text="Client (HP user)", font=("Arial", 10, "bold"))
        self.rr_client_text = self.canvas_rr.create_text(100, 70, text="Menunggu...", font=("Arial", 9))

        # server
        self.canvas_rr.create_rectangle(450, 20, 550, 100, fill="lightcoral", outline="black")
        self.canvas_rr.create_text(500, 60, text="Server Cuaca", font=("Arial", 10, "bold"))

        # garis simulasi komuniskai
        self.rr_line = self.canvas_rr.create_line(150, 60, 450, 60, dash=(4, 4), width=2, arrow=tk.BOTH)
        self.rr_status_komunikasi = self.canvas_rr.create_text(300, 45, text="Idle", font=("Arial", 10), fill="gray")

    # fungsi gambar node pub-sub
    def draw_pub_sub_nodes(self):
        # publisher
        self.canvas_ps.create_rectangle(50, 20, 150, 100, fill="lightcoral", outline="black")
        self.canvas_ps.create_text(100, 60, text="Sensor (Pub)", font=("Arial", 10, "bold"))

        # broker
        self.canvas_ps.create_rectangle(250, 20, 350, 100, fill="lightyellow", outline="black")
        self.canvas_ps.create_text(300, 60, text="Broker", font=("Arial", 10, "bold"))

        # subscriber (HP)
        self.canvas_ps.create_rectangle(450, 20, 550, 100, fill="lightblue", outline="black")
        self.canvas_ps.create_text(500, 40, text="Sub (HP user)", font=("Arial", 10, "bold"))
        self.ps_sub_text = self.canvas_ps.create_text(500, 70, text="Menunggu...", font=("Arial", 9))

        # garis simulasi komunikasi
        self.ps_line_1 = self.canvas_ps.create_line(150, 60, 250, 60, dash=(4, 4), width=2, arrow=tk.LAST)
        self.ps_line_2 = self.canvas_ps.create_line(350, 60, 450, 60, dash=(4, 4), width=2, arrow=tk.LAST)
        self.ps_status_komunikasi = self.canvas_ps.create_text(300, 15, text="Idle", font=("Arial", 10), fill="gray")


    # logic simulasi
    def toggle_simulasi(self):
        if not self.is_running:
            self.is_running = True
            self.btn_mulai.config(text="Hentikan Simulasi", bg="red")
            self.waktu_mulai = time.time()
            self.rr_pesan_sukses = 0
            self.ps_pesan_sukses = 0
            
            # mulaui proses simul
            self.update_cuaca()
            self.req_res_loop()
            self.update_metrik_loop()
        else:
            self.is_running = False
            self.btn_mulai.config(text="Mulai Simulasi", bg="green")

    # fungsi acak suhu tiap 2 detik dan logic panas/hujan
    def update_cuaca(self):
        """Fungsi mengacak suhu setiap 2 detik dan mengecek logika Pub-Sub"""
        if not self.is_running:
            return

        # acak suhu
        suhu_baru = random.randint(20, 40)
        status_lama = self.status_cuaca
        status_baru = "Panas" if suhu_baru > 30 else "Hujan"

        # update ui
        self.suhu_sekarang = suhu_baru
        self.status_cuaca = status_baru
        self.lbl_suhu_global.config(text=f"Suhu Global: {self.suhu_sekarang} °C\nStatus: {self.status_cuaca}")

        # trigger pub-sub jika stauts cuaca
        if status_lama != status_baru:
            self.jalankan_pub_sub()

        # jalankan tiap 2 detik
        self.root.after(2000, self.update_cuaca)

    # fungsi simulasi req-res
    def req_res_loop(self):
        """Fungsi simulasi Client meminta data setiap 1 detik"""
        if not self.is_running:
            return

        latensi = self.latensi_var.get()
        
        # client Minta Data
        self.canvas_rr.itemconfig(self.rr_status_komunikasi, text="Client Requesting...", fill="blue")
        self.canvas_rr.itemconfig(self.rr_line, fill="blue")
        
        # server terima responn
        def terima_respon():
            if not self.is_running: return
            self.canvas_rr.itemconfig(self.rr_status_komunikasi, text=f"Server Respon: {self.status_cuaca}", fill="green")
            self.canvas_rr.itemconfig(self.rr_line, fill="green")
            self.canvas_rr.itemconfig(self.rr_client_text, text=f"Data: {self.status_cuaca}")
            self.rr_pesan_sukses += 2 
            
            self.root.after(500, lambda: self.reset_garis_rr())

        self.root.after(latensi, terima_respon)

        # ulang requset tiap 1 detik
        self.root.after(1000, self.req_res_loop)

    # fungsi simulasi pub-sub
    def jalankan_pub_sub(self):
        """Fungsi pengiriman pesan satu arah jika kondisi terpenuhi"""
        latensi = self.latensi_var.get()

        # pub kirim ke broker kalo ada trigger 
        self.canvas_ps.itemconfig(self.ps_status_komunikasi, text="Pub -> Broker -> Sub", fill="orange")
        self.canvas_ps.itemconfig(self.ps_line_1, fill="orange")

        # broker terima dan teruskan ke subscriber
        def broker_terima():
            if not self.is_running: return
            self.canvas_ps.itemconfig(self.ps_line_2, fill="green")
            self.ps_pesan_sukses += 1 
            
            def sub_terima():
                if not self.is_running: return
                self.canvas_ps.itemconfig(self.ps_sub_text, text=f"Update: {self.status_cuaca}")
                self.ps_pesan_sukses += 1 # Pesan ke sub
                self.root.after(500, lambda: self.reset_garis_ps())
            
            self.root.after(latensi, sub_terima)

        self.root.after(latensi, broker_terima)

    def reset_garis_rr(self):
        self.canvas_rr.itemconfig(self.rr_line, fill="black")
        self.canvas_rr.itemconfig(self.rr_status_komunikasi, text="Idle", fill="gray")

    def reset_garis_ps(self):
        self.canvas_ps.itemconfig(self.ps_line_1, fill="black")
        self.canvas_ps.itemconfig(self.ps_line_2, fill="black")
        self.canvas_ps.itemconfig(self.ps_status_komunikasi, text="Idle", fill="gray")

    # fungsi mengihtuing perbandingan metrik 
    def update_metrik_loop(self):
        """Memperbarui tabel metrik setiap 1 detik"""
        if not self.is_running:
            return

        waktu_berjalan = time.time() - self.waktu_mulai
        if waktu_berjalan > 0:
            tp_rr = self.rr_pesan_sukses / waktu_berjalan
            tp_ps = self.ps_pesan_sukses / waktu_berjalan
        else:
            tp_rr = tp_ps = 0

        latensi = self.latensi_var.get()

        # update tabel perbandingan
        self.tabel_metrik.item("rr", values=("Request-Response", latensi, self.rr_pesan_sukses, f"{tp_rr:.2f}"))
        self.tabel_metrik.item("ps", values=("Publish-Subscribe", latensi, self.ps_pesan_sukses, f"{tp_ps:.2f}"))

        self.root.after(1000, self.update_metrik_loop)

if __name__ == "__main__":
    root = tk.Tk()
    app = DistribusiSimulasiApp(root)
    root.mainloop()