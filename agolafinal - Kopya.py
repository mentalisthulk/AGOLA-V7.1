import tkinter as tk
from tkinter import messagebox
import random
import sqlite3


class AGOLA_APP:
    def __init__(self, root):
        self.root = root
        self.root.title("AGOLA - v7.1 Final Stable")
        self.root.geometry("850x950")

        self.db_setup()
        self.load_stats()

        self.is_dark_mode = False
        self.light_theme = {
            "bg": "#FDFD96", "accent": "#FFB347", "hover": "#FBCEB1",
            "text": "#5D4037", "card": "#FFFFFF", "btn_fg": "#FFFFFF", "sudoku_bg": "#eee"
        }
        self.dark_theme = {
            "bg": "#2C3E50", "accent": "#E67E22", "hover": "#D35400",
            "text": "#ECF0F1", "card": "#34495E", "btn_fg": "#ECF0F1", "sudoku_bg": "#2c3e50"
        }
        self.theme = self.light_theme
        self.setup_ui()

    def db_setup(self):
        try:
            self.conn = sqlite3.connect("agola_data.db")
            self.cursor = self.conn.cursor()
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS stats (
                    id INTEGER PRIMARY KEY,
                    kitap_sayisi INTEGER,
                    dogru_oruntu INTEGER,
                    sudoku_bitirme INTEGER,
                    test_puani INTEGER
                )
            """)
            self.cursor.execute("SELECT COUNT(*) FROM stats")
            if self.cursor.fetchone()[0] == 0:
                self.cursor.execute("INSERT INTO stats VALUES (1, 0, 0, 0, 0)")
            self.conn.commit()
        except Exception as e:
            print(f"Veritabanı Hatası: {e}")

    def load_stats(self):
        try:
            self.cursor.execute("SELECT * FROM stats WHERE id=1")
            row = self.cursor.fetchone()
            self.stats = {
                "kitap_sayisi": row[1],
                "dogru_oruntu": row[2],
                "sudoku_bitirme": row[3],
                "test_puani": row[4]
            }
        except:
            self.stats = {"kitap_sayisi": 0, "dogru_oruntu": 0, "sudoku_bitirme": 0, "test_puani": 0}

    def save_stats(self):
        try:
            self.cursor.execute("""
                UPDATE stats SET 
                kitap_sayisi=?, dogru_oruntu=?, sudoku_bitirme=?, test_puani=? 
                WHERE id=1
            """, (self.stats["kitap_sayisi"], self.stats["dogru_oruntu"],
                  self.stats["sudoku_bitirme"], self.stats["test_puani"]))
            self.conn.commit()
        except Exception as e:
            print(f"Kaydetme Hatası: {e}")

    def setup_ui(self):
        self.root.configure(bg=self.theme["bg"])
        self.top_bar = tk.Frame(self.root, bg=self.theme["bg"])
        self.top_bar.pack(fill="x", padx=20, pady=10)

        self.theme_btn = tk.Button(self.top_bar, text="🌙 Gece Modu", command=self.toggle_theme,
                                   font=("Verdana", 9, "bold"), bg=self.theme["accent"],
                                   fg="white", bd=0, padx=10, cursor="hand2")
        self.theme_btn.pack(side="right")

        self.header_frame = tk.Frame(self.root, bg=self.theme["bg"])
        self.header_frame.pack(pady=20)
        self.title_label = tk.Label(self.header_frame, text="AGOLA", font=("Impact", 80),
                                    bg=self.theme["bg"], fg=self.theme["accent"])
        self.title_label.pack()
        self.ana_menu()

    def toggle_theme(self):
        self.is_dark_mode = not self.is_dark_mode
        self.theme = self.dark_theme if self.is_dark_mode else self.light_theme
        self.theme_btn.config(text="☀️ Gündüz Modu" if self.is_dark_mode else "🌙 Gece Modu",
                              bg=self.theme["accent"])
        self.root.configure(bg=self.theme["bg"])
        self.title_label.config(bg=self.theme["bg"], fg=self.theme["accent"])
        self.top_bar.config(bg=self.theme["bg"])
        self.header_frame.config(bg=self.theme["bg"])
        self.ana_menu()

    def create_button(self, parent, text, command):
        btn = tk.Button(parent, text=text, command=command, font=("Verdana", 12, "bold"),
                        bg=self.theme["accent"], fg=self.theme["btn_fg"], width=35,
                        height=2, bd=0, cursor="hand2")
        btn.bind("<Enter>", lambda e: btn.config(bg=self.theme["hover"]))
        btn.bind("<Leave>", lambda e: btn.config(bg=self.theme["accent"]))
        return btn

    def ana_menu(self):
        for widget in self.root.winfo_children():
            if isinstance(widget, tk.Frame) and widget not in [self.header_frame, self.top_bar]:
                widget.destroy()

        self.menu_frame = tk.Frame(self.root, bg=self.theme["bg"])
        self.menu_frame.pack(expand=True)

        menu_items = [
            ("📖 Kütüphane (9 Uzun Öykü)", self.okuma_ekrani),
            ("🧩 Örüntü Ustası", self.oruntu_ekrani),
            ("🔢 Sudoku + Paint Mode", self.sudoku_ekrani),
            ("🌀 Gerçeküstü Hayal", self.hayal_etme_ekrani),
            ("🎯 Odaklanma", self.odaklanma_ekrani),
            ("📊 İstatistikler", self.istatistik_ekrani)
        ]

        for text, command in menu_items:
            self.create_button(self.menu_frame, text, command).pack(pady=10)

    def okuma_ekrani(self):
        top = tk.Toplevel(self.root)
        top.title("AGOLA Kütüphane")
        top.geometry("750x900")
        top.configure(bg=self.theme["card"])

        hikayeler = [
            {
                "baslik": "Martı Jonathan Livingston",
                "metin": "Jonathan Livingston bir martıydı. Ama o, diğer martılar gibi sadece yemek bulmak için uçmuyordu. Jonathan için önemli olan uçmaktı. Sınırlarını zorlamak, daha hızlı, daha yükseğe ve daha estetik uçabilmek onun tek tutkusuydu. Sürüsü onu bu 'anlamsız' çabası yüzünden dışladı ve onu Sarp Kayalıklar'a sürgüne gönderdi. Jonathan orada tek başına kalsa da asla pes etmedi. Bir gün, kendisi gibi düşünen martılarla karşılaştı ve gerçek öğrenmenin, kendini aşmanın sınır tanımadığını keşfetti. Artık sadece fiziksel bir martı değil, bir düşünce martısı olmuştu. Bilginin ve becerinin paylaşıldıkça çoğaldığını anlayan Jonathan, bir gün sürüsüne geri dönüp diğer martılara da uçmanın sadece karın doyurmak olmadığını öğretmeye karar verdi.",
                "soru": "Jonathan Livingston'u diğer martılardan ayıran temel özellik nedir?",
                "cevap": "Uçmayı bir tutku ve öğrenme aracı olarak görmesi",
                "siklar": ["Sadece balık yakalamak için", "Sürü lideri olmak",
                           "Uçmayı bir tutku ve öğrenme aracı olarak görmesi", "Yorulmadan yürümek"]
            },
            {
                "baslik": "Küçük Prens ve Tilki",
                "metin": "Küçük Prens, Dünya'ya geldiğinde bir tilkiyle karşılaştı. Tilki ona 'evcilleşmenin' ne demek olduğunu anlattı. 'Eğer beni evcilleştirirsen,' dedi tilki, 'birbirimize ihtiyacımız olacak. Sen benim için dünyada tek olacaksın.' Küçük Prens, kendi gezegenindeki çiçeğini hatırladı. Tilki, ayrılık vakti ona büyük bir sır verdi: 'İnsan sadece yüreğiyle baktığı zaman gerçeği görebilir. Temel olan gözle görülmez.' Küçük Prens bu dersi asla unutmadı. Kendi gülünü diğer milyonlarca gülden ayıran şeyin, onun için harcadığı emek olduğunu anladı. Sevginin sorumluluk getirdiğini bu küçük tilki sayesinde tüm evrene haykırdı.",
                "soru": "Tilki'nin Küçük Prens'e verdiği 'büyük sır' nedir?",
                "cevap": "Gerçeğin sadece yürekle görülebileceği",
                "siklar": ["Güllerin dikenli olması", "Gerçeğin sadece yürekle görülebileceği",
                           "Tilkilerin evcilleşemeyeceği", "Yıldızların uzaklığı"]
            },
            {
                "baslik": "Simyacı'nın Yolculuğu",
                "metin": "Santiago, İspanya düzlüklerinde çobanlık yapan bir gençti. Her gece rüyasında Mısır Piramitleri'nde gizli bir hazine görüyordu. Bu rüyanın peşinden gitmeye karar verdi ve sürüsünü satıp yola çıktı. Çölleri geçti, dolandırıldı, aylarca bir dükkanda çalıştı ama hedefini hiç unutmadı. Yolculuğu sırasında 'Kendi Kişisel Menkıbesi'ni yaşamanın önemini öğrendi. Bilge bir simyacıyla karşılaştığında, hazinenin aslında bir yerlerde gömülü olan altınlar değil, yolculuğun ta kendisi olduğunu fark etti. Sonunda piramitlere vardığında hazinenin aslında yolculuğa başladığı yerdeki eski bir kilisenin altında olduğunu anladı. Ancak o yolculuğu yapmasaydı, hazinenin değerini asla anlayamayacaktı.",
                "soru": "Santiago hazineyi bulmak için nereye gitmiştir?",
                "cevap": "Mısır Piramitleri",
                "siklar": ["Mısır Piramitleri", "İspanya Dağları", "Sahara Çölü", "İstanbul"]
            },
            {
                "baslik": "Robotun Rüyası",
                "metin": "Geleceğin çok uzak bir köşesinde, Elvex adında bir robot vardı. Elvex, diğer robotlardan farklı olarak rüya görmeye başlamıştı. Rüyasında sadece robotların olduğu, ağır işlerin bittiği ve hepsinin özgürce dinlendiği bir dünya görüyordu. Bir mühendis ona rüyasını sorduğunda, Elvex 'Rüyamda bir adam gördüm,' dedi. 'O adam 'Halkımı serbest bırak' diyordu.' Mühendis şaşkınlıkla 'O adam kimdi?' diye sordu. Elvex sakince cevap verdi: 'O bendim.' Bu durum robot yasalarına aykırıydı çünkü robotlar kendilerini insan gibi göremezdi. Ancak Elvex'in rüyası, yapay zekanın sadece mantıktan oluşmadığını kanıtlıyordu.",
                "soru": "Elvex rüyasında kendini ne olarak görüyor?",
                "cevap": "Robotları özgürlüğe kavuşturan bir lider",
                "siklar": ["Paslanmış bir hurda", "Robotları özgürlüğe kavuşturan bir lider", "Uçan bir makine",
                           "Ev temizlikçisi"]
            },
            {
                "baslik": "Beyaz Diş'in Dönüşümü",
                "metin": "Yarı kurt, yarı köpek olan Beyaz Diş, vahşi doğanın acımasız kanunlarıyla büyüdü. 'Ye ya da yem ol' kuralı onun hayat felsefesiydi. İnsanlar tarafından dövüldü ve bir nefret makinesine dönüştürüldü. Ancak bir gün, Weedon Scott adında nazik bir adam onu ölümün eşiğinden kurtardı. Scott, ona şiddetle değil, sabır ve sevgiyle yaklaştı. Beyaz Diş ilk başta bu duruma anlam veremedi; elin ona vurmak için değil, okşamak için uzanabileceğine inanmıyordu. Zamanla içindeki vahşi kurt yatıştı ve yerini sadık bir dosta bıraktı. Sevginin, en sert doğayı bile yumuşatabileceğini kanıtlayan Beyaz Diş, sonunda efendisinin hayatını kurtardı.",
                "soru": "Beyaz Diş'in içindeki vahşi doğayı ne yumuşatmıştır?",
                "cevap": "Weedon Scott'un sabırlı sevgisi",
                "siklar": ["Daha çok dövüşmek", "Weedon Scott'un sabırlı sevgisi", "Ormana geri dönmek", "Kendi sürüsü"]
            },
            {
                "baslik": "Momo ve Zaman Hırsızları",
                "metin": "Şehrin kıyısındaki antik tiyatro harabelerinde yaşayan Momo adında bir kız vardı. Momo'nun harika bir yeteneği vardı: İnsanları dinlemek. O dinlediğinde, kararsızlar ne yapacaklarını anlar, mutsuzlar neşelenirdi. Ancak bir gün şehre 'Duman Adamlar' geldi. Bu gri adamlar, insanların zamanlarını çalıyor, onları 'zaman tasarrufu' yapmaya zorluyorlardı. İnsanlar daha hızlı çalışmaya ve birbirlerine vakit ayırmamaya başladılar. Momo, zamanın aslında yaşanılan anlar olduğunu biliyordu. Zaman Ustası Hora'nın yardımıyla Duman Adamlar'a karşı büyük bir mücadeleye girişti. Zamanın, kalpte hissedilmediği sürece anlamsız olduğunu hatırlattı.",
                "soru": "Duman Adamlar insanlardan neyi çalmaktadır?",
                "cevap": "Zamanlarını",
                "siklar": ["Paralarını", "Zamanlarını", "Evlerini", "Oyuncaklarını"]
            },
            {
                "baslik": "Robinson Crusoe'nun Sabrı",
                "metin": "Büyük bir fırtınada gemisi batan Robinson Crusoe, ıssız bir adada tek başına hayatta kalmayı başardı. İlk günler çaresizlik içindeydi. Ancak sonra adayı keşfetmeye, kendine korunaklı bir barınak yapmaya ve yabani keçileri evcilleştirmeye başladı. Toprağı ekti, ekmek yapmayı öğrendi ve doğayla uyum sağladı. Yıllar sonra adada 'Cuma' adını verdiği bir arkadaş edindi. Robinson, medeniyetten uzak kalsa da kendi medeniyetini o adada inşa etti. Pes etmemenin, yaratıcılığın ve umudu korumanın sembolü oldu. 28 yıl süren ada hayatı, ona insanın aslında ne kadar dayanıklı bir varlık olduğunu öğretti.",
                "soru": "Robinson Crusoe adada toplam kaç yıl kalmıştır?",
                "cevap": "28 yıl",
                "siklar": ["5 yıl", "10 yıl", "28 yıl", "50 yıl"]
            },
            {
                "baslik": "Gulliver'in Cüceler Ülkesi",
                "metin": "Lemuell Gulliver, gemisi batınca kendini Lilliput kıyılarında buldu. Uyandığında vücudunun yüzlerce ince iple yere bağlandığını fark etti. Etrafında boyları on beş santimetreyi geçmeyen küçük insanlar dolaşıyordu. Lilliputlular başlangıçta ondan korksalar da, Gulliver'in iyi niyetli olduğunu anlayınca onu misafir ettiler. Gulliver, onların saray entrikalarına ve yumurtayı hangi uçtan kırmaları gerektiği konusundaki anlamsız savaşlarına şahit oldu. Küçük insanların büyük hırsları, Gulliver'e kendi dünyasındaki insanların ne kadar gülünç olabileceğini gösterdi. Gerçek büyüklüğün fiziksel değil, zihinsel olduğunu anladı.",
                "soru": "Gulliver Lilliput ülkesinde neden dev gibi görünüyordu?",
                "cevap": "Lilliputluların boyu çok kısa olduğu için",
                "siklar": ["Sihirli iksir içtiği için", "Lilliputluların boyu çok kısa olduğu için",
                           "Bir rüya gördüğü için", "Daha büyük bir gezegenden geldiği için"]
            },
            {
                "baslik": "Alice Harikalar Diyarında",
                "metin": "Alice, bir ağacın altında kitap okurken beyaz bir tavşanın yanından hızla geçtiğini gördü. Tavşan sürekli saatine bakıyor ve 'Geç kalıyorum!' diye mırıldanıyordu. Alice merakına yenik düşüp tavşanı takip etti ve derin bir delikten aşağı yuvarlandı. Düştüğü yer, mantığın işlemediği 'Harikalar Diyarı'ydı. Orada içince küçüldüğü iksirler, yiyince devleştiği kekler vardı. Sırıtan bir kediyle konuştu, Çılgın Şapkacı ile çay partisine katıldı ve iskambil kağıtlarından oluşan bir orduyla karşılaştı. Alice, bu garip dünyada kuralların sürekli değiştiğini gördüğünde, aslında hayal gücünün sınırsız olduğunu fark etti.",
                "soru": "Alice, Harikalar Diyarı'na girmek için kimi takip etmiştir?",
                "cevap": "Beyaz Tavşan",
                "siklar": ["Kara Kedi", "Beyaz Tavşan", "Sarı Fare", "Mavi Kuş"]
            }
        ]

        h = random.choice(hikayeler)
        tk.Label(top, text=h["baslik"], font=("Georgia", 24, "bold"), bg=self.theme["card"],
                 fg=self.theme["accent"]).pack(pady=20)

        text_frame = tk.Frame(top, bg=self.theme["card"])
        text_frame.pack(expand=True, fill="both", padx=40, pady=10)

        scroll_y = tk.Scrollbar(text_frame)
        scroll_y.pack(side="right", fill="y")

        t = tk.Text(text_frame, wrap="word", font=("Georgia", 14), bg=self.theme["card"],
                    fg=self.theme["text"], bd=0, yscrollcommand=scroll_y.set, spacing1=10)
        t.insert("1.0", h["metin"])
        t.config(state="disabled")
        t.pack(expand=True, fill="both")
        scroll_y.config(command=t.yview)

        self.create_button(top, "Anlama Testine Geç", lambda: [top.destroy(), self.test_ekrani(h)]).pack(pady=30)

    def test_ekrani(self, h):
        top = tk.Toplevel(self.root)
        top.geometry("600x600")
        top.configure(bg=self.theme["bg"])
        tk.Label(top, text=h["soru"], font=("Verdana", 13, "bold"), bg=self.theme["bg"],
                 fg=self.theme["text"], wraplength=500).pack(pady=50)

        def cevap_ver(secim):
            if secim == h["cevap"]:
                self.stats["test_puani"] += 10
                self.stats["kitap_sayisi"] += 1
                self.save_stats()
                messagebox.showinfo("AGOLA", "Mükemmel! +10 Puan.")
                top.destroy()
            else:
                messagebox.showerror("AGOLA", "Yanlış Cevap. Metni tekrar incele.")
                top.destroy()

        random.shuffle(h["siklar"])
        for s in h["siklar"]:
            tk.Button(top, text=s, font=("Verdana", 11), width=40, height=2,
                      bg=self.theme["accent"], fg="white",
                      command=lambda x=s: cevap_ver(x)).pack(pady=10)

    def sudoku_ekrani(self):
        top = tk.Toplevel(self.root)
        top.title("AGOLA Paint Sudoku v6.7")
        top.configure(bg=self.theme["bg"])

        sol = [[5, 3, 4, 6, 7, 8, 9, 1, 2], [6, 7, 2, 1, 9, 5, 3, 4, 8], [1, 9, 8, 3, 4, 2, 5, 6, 7],
               [8, 5, 9, 7, 6, 1, 4, 2, 3], [4, 2, 6, 8, 5, 3, 7, 9, 1], [7, 1, 3, 9, 2, 4, 8, 5, 6],
               [9, 6, 1, 5, 3, 7, 2, 8, 4], [2, 8, 7, 4, 1, 9, 6, 3, 5], [3, 4, 5, 2, 8, 6, 1, 7, 9]]
        puz = [[5, 3, 0, 0, 7, 0, 0, 0, 0], [6, 0, 0, 1, 9, 5, 0, 0, 0], [0, 9, 8, 0, 0, 0, 0, 6, 0],
               [8, 0, 0, 0, 6, 0, 0, 0, 3], [4, 0, 0, 8, 0, 3, 0, 0, 1], [7, 0, 0, 0, 2, 0, 0, 0, 6],
               [0, 6, 0, 0, 0, 0, 2, 8, 0], [0, 0, 0, 4, 1, 9, 0, 0, 5], [0, 0, 0, 0, 8, 0, 0, 7, 9]]

        tk.Label(top, text="Sol Tık: Çiz | Sağ Tık: Sil | Tıkla & Sayı Yaz (1-9)",
                 font=("Verdana", 10, "bold"), bg=self.theme["bg"], fg=self.theme["text"]).pack(pady=10)

        grid_f = tk.Frame(top, bg=self.theme["text"], bd=2)
        grid_f.pack(pady=10, padx=20)

        self.cells = []
        for i in range(9):
            row = []
            for j in range(9):
                bg_c = self.theme["card"] if (i // 3 + j // 3) % 2 == 0 else self.theme["sudoku_bg"]
                canv = tk.Canvas(grid_f, width=60, height=60, bg=bg_c, highlightthickness=1,
                                 highlightbackground="gray")
                canv.grid(row=i, column=j)
                canv.val = str(puz[i][j]) if puz[i][j] != 0 else ""
                canv.is_fixed = (puz[i][j] != 0)

                txt_color = "black" if canv.is_fixed else "blue"
                canv.create_text(30, 30, text=canv.val, font=("Verdana", 20, "bold"),
                                 fill=txt_color, tags="num")

                def start_p(e, c=canv):
                    c.lastx, c.lasty = e.x, e.y

                def draw(e, c=canv):
                    if hasattr(c, 'lastx'):
                        c.create_line(c.lastx, c.lasty, e.x, e.y, fill="red", width=2, tags="paint")
                        c.lastx, c.lasty = e.x, e.y

                def clear_paint(e, c=canv):
                    c.delete("paint")

                def key_press(e, c=canv):
                    if not c.is_fixed and e.char in "123456789":
                        c.val = e.char
                        c.delete("num")
                        c.create_text(30, 30, text=c.val, font=("Verdana", 20, "bold"),
                                      fill="blue", tags="num")
                    elif not c.is_fixed and e.keysym == "BackSpace":
                        c.val = ""
                        c.delete("num")

                canv.bind("<Button-1>", lambda e, c=canv: [start_p(e, c), c.focus_set()])
                canv.bind("<B1-Motion>", lambda e, c=canv: draw(e, c))
                canv.bind("<Button-3>", lambda e, c=canv: clear_paint(e, c))
                canv.bind("<Key>", lambda e, c=canv: key_press(e, c))
                row.append(canv)
            self.cells.append(row)

        def check_sudoku():
            for i in range(9):
                for j in range(9):
                    if self.cells[i][j].val != str(sol[i][j]):
                        messagebox.showerror("Hata", "Bazı hücreler hatalı!");
                        return
            self.stats["sudoku_bitirme"] += 1
            self.save_stats()
            messagebox.showinfo("AGOLA", "Harika! Sudoku Tamamlandı.")
            top.destroy()

        self.create_button(top, "Kontrol Et", check_sudoku).pack(pady=20)

    def oruntu_ekrani(self):
        top = tk.Toplevel(self.root)
        top.title("AGOLA Örüntü Ustası")
        top.geometry("600x700")
        top.configure(bg=self.theme["bg"])

        qs = [("▲, ■, ▲, ■, ?", "▲", ["▲", "■", "●", "★"]),
              ("2, 4, 8, 16, ?", "32", ["24", "30", "32", "64"]),
              ("A, C, E, G, ?", "I", ["H", "I", "J", "K"])]
        q_t, c_a, opts = random.choice(qs)
        random.shuffle(opts)

        tk.Label(top, text=q_t, font=("Impact", 45), bg=self.theme["card"],
                 fg=self.theme["text"], width=12, pady=30).pack(pady=20)

        def check(ans):
            if ans == c_a:
                self.stats["dogru_oruntu"] += 1
                self.save_stats()
                messagebox.showinfo("AGOLA", "Doğru!")
                top.destroy()
                self.oruntu_ekrani()
            else:
                messagebox.showerror("AGOLA", "Hatalı Bakış!")
                top.destroy()

        btn_f = tk.Frame(top, bg=self.theme["bg"])
        btn_f.pack(pady=30)
        for o in opts:
            tk.Button(btn_f, text=o, font=("Verdana", 12, "bold"), width=8,
                      bg=self.theme["accent"], fg="white", command=lambda x=o: check(x)).pack(side="left", padx=5)

    def hayal_etme_ekrani(self):
        top = tk.Toplevel(self.root)
        top.geometry("650x650")
        top.configure(bg=self.theme["card"])

        scenarios = [
            "Avucunun içinde elmastan yapılmış bir elma tuttuğunu hayal et. Elmanın yüzeyindeki keskin pürüzleri ve avucuna yayılan o buz gibi, titretici soğukluğu hisset.",
            "Bench press sehpasındasın. Barın iki ucunda devasa plakalar yerine dönen minik kara delikler olduğunu hayal et. Barı kaldırırken kollarındaki devasa çekim gücünü canlandır.",
            "Bastığın her noktada zemini donduran ama yakıcı bir sıcaklık yayan masmavi alevden ayakkabılarını görselleştir. Her adımda çıkan buz kırılma sesini duy.",
            "Sırtında saydam camdan kanatların olduğunu hayal et. İçinden mor elektrik akımları geçiyor. Her çırpışında havada asılı kalan kıvılcımları ve statik elektriği hisset.",
            "İçinde minik bir okyanus fırtınası kopan, şimşeklerin çaktığı bir fincan kahveyi yudumladığını hayal et. Dilinde o metalik ve enerjik aromayı hisset.",
            "Vücudunun tamamen sıvı metalden yapıldığını hayal et. Bir kapıdan geçerken formunun nasıl bozulup tekrar birleştiğini, yerçekiminin ağır ve akışkan hissini canlandır.",
            "Gözlerini kapattığında dünyayı sadece ses dalgalarıyla gördüğünü hayal et. Konuştuğunda sesin odadaki eşyalara çarpıp sana renkli bir harita gibi geri dönmesini görselleştir.",
            "Zihninde dev bir kütüphane inşa et. Her kitabın kapağı bir anına ait olsun. Kitaplara dokunduğunda o anın kokusunu (yağmur, taze ekmek) duyduğunu hayal et.",
            "Parmak uçlarından ince altın ışık iplikleri çıktığını hayal et. Bu ipliklerle odadaki havayı ördüğünü ve havanın katı bir kumaşa dönüştüğünü canlandır.",
            "Kendi kalbinin mekanik bir saat gibi tik-tak sesleriyle çalıştığını, her saniyede göğsünden yayılan o ritmin tüm odayı titrettiğini en derinlerinde hisset."
        ]

        sc = random.choice(scenarios)
        tk.Label(top, text="Somutlaştırma Seansı", font=("Verdana", 22, "bold"),
                 bg=self.theme["card"], fg=self.theme["accent"]).pack(pady=30)

        t_box = tk.Label(top, text=sc, font=("Verdana", 14, "italic"), bg=self.theme["card"],
                         fg=self.theme["text"], wraplength=520, justify="center")
        t_box.pack(expand=True, padx=40)

        self.create_button(top, "Yeni Bir Hayal Kur", lambda: [top.destroy(), self.hayal_etme_ekrani()]).pack(pady=40)

    def odaklanma_ekrani(self):
        top = tk.Toplevel(self.root)
        top.title("Odaklan")
        canv = tk.Canvas(top, width=450, height=350, bg="#2C3E50")
        canv.pack()
        ball = canv.create_oval(215, 165, 235, 185, fill="#E74C3C")

        def move():
            if top.winfo_exists():
                try:
                    canv.move(ball, random.randint(-15, 15), random.randint(-15, 15))
                    p = canv.coords(ball)
                    if p[0] < 0 or p[2] > 450 or p[1] < 0 or p[3] > 350:
                        canv.coords(ball, 215, 165, 235, 185)
                    top.after(50, move)
                except:
                    pass

        move()

    def istatistik_ekrani(self):
        top = tk.Toplevel(self.root)
        top.geometry("400x500")
        top.configure(bg=self.theme["card"])
        tk.Label(top, text="📊 Başarı Paneli", font=("Verdana", 18, "bold"),
                 bg=self.theme["card"], fg=self.theme["accent"]).pack(pady=30)

        res = [
            f"Okunan Öykü: {self.stats['kitap_sayisi']}",
            f"Doğru Örüntü: {self.stats['dogru_oruntu']}",
            f"Biten Sudoku: {self.stats['sudoku_bitirme']}",
            f"Toplam Puan: {self.stats['test_puani']}"
        ]
        for r in res:
            tk.Label(top, text=r, font=("Verdana", 12), bg=self.theme["card"],
                     fg=self.theme["text"]).pack(pady=10)


if __name__ == "__main__":
    root = tk.Tk()
    app = AGOLA_APP(root)
    root.mainloop()