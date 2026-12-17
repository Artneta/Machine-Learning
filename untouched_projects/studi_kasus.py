from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

doc = Document()

# Pengaturan Kertas A4 & Margin
for section in doc.sections:
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(2.54)
    section.right_margin = Cm(2.54)

# Gaya Default: Times New Roman 12pt, Spasi 1.5
style_normal = doc.styles["Normal"]
style_normal.font.name = "Times New Roman"
style_normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
style_normal.font.size = Pt(12)
style_normal.paragraph_format.line_spacing = 1.5


def add_cover_line(text, size=12, bold=False, space_after=6):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.5
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(size)
    run.bold = bold
    return p


# --- HALAMAN 1: HALAMAN SAMPUL / COVER ---
add_cover_line("TUGAS STUDI KASUS", size=14, bold=True, space_after=4)
add_cover_line("FUNGSI PENGENDALIAN", size=14, bold=True, space_after=12)

# Jarak kosong untuk ruang logo kampus
for _ in range(5):
    add_cover_line("", size=12, bold=False, space_after=12)

add_cover_line("Disusun Oleh:", size=12, bold=False, space_after=2)
add_cover_line("Algren Caesar Hery Marjono", size=12, bold=False, space_after=2)
add_cover_line("NIM. 260811020005", size=12, bold=False, space_after=12)

# Jarak kosong menuju bagian bawah cover
for _ in range(5):
    add_cover_line("", size=12, bold=False, space_after=12)

add_cover_line(
    "PROGRAM STUDI ILMU ADMINISTRASI BISNIS", size=12, bold=True, space_after=2
)
add_cover_line(
    "FAKULTAS ILMU SOSIAL DAN ILMU POLITIK", size=12, bold=True, space_after=2
)
add_cover_line("Universitas Sam Ratulangi Manado", size=12, bold=True, space_after=2)
add_cover_line("2026", size=12, bold=True, space_after=0)

# Page Break ke Halaman 2
doc.add_page_break()


# --- HALAMAN 2: ISI STUDI KASUS ---
def add_heading_section(title):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.5
    run = p.add_run(title)
    run.font.name = "Times New Roman"
    run.font.size = Pt(12)
    run.bold = True


def add_body_paragraph(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.5
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(12)


add_heading_section("1. Latar Belakang Kasus")
add_body_paragraph(
    "PT Nusantara Niaga Sejahtera merupakan perusahaan distribusi barang kebutuhan pokok yang memiliki lima "
    "cabang operasional. Pada awal tahun 2026, pimpinan perusahaan telah menetapkan target penjualan bulanan, "
    "membagi tugas tiap divisi secara jelas, serta memberikan arahan kerja kepada seluruh kepala cabang. "
    "Namun, memasuki pertengahan tahun, laporan kinerja menunjukkan bahwa tiga dari lima cabang mengalami "
    "keterlambatan pengiriman barang hingga rata-rata empat hari dari jadwal yang ditetapkan, disertai selisih "
    "stok barang di gudang sebesar 12% yang tidak tercatat dalam laporan administrasi."
)
add_body_paragraph(
    "Hasil penelusuran menunjukkan bahwa permasalahan tersebut muncul karena pimpinan pusat tidak menetapkan "
    "standar evaluasi berkala dan hanya memeriksa laporan pada akhir semester. Kepala cabang juga tidak memiliki "
    "pedoman pengawasan harian terhadap pencatatan keluar-masuk barang di gudang, sehingga kesalahan administrasi "
    "dan keterlambatan kerja dibiarkan berlarut-larut tanpa koreksi sejak dini. Kondisi ini mencerminkan tidak "
    "berjalannya fungsi pengendalian (controlling) dalam proses administrasi perusahaan."
)

add_heading_section("2. Rumusan Masalah")
add_body_paragraph(
    "1. Mengapa keterlambatan pengiriman dan selisih pencatatan stok barang dapat terjadi pada PT Nusantara Niaga "
    "Sejahtera apabila ditinjau dari konsep fungsi pengendalian dalam Pengantar Ilmu Administrasi?"
)
add_body_paragraph(
    "2. Bagaimana langkah-langkah penerapan fungsi pengendalian yang tepat untuk memperbaiki masalah tersebut dan "
    "menjaga kelancaran administrasi perusahaan ke depannya?"
)

add_heading_section("3. Analisis & Pembahasan")
add_body_paragraph(
    "Dalam Pengantar Ilmu Administrasi, fungsi pengendalian (controlling) merupakan fungsi fundamental setelah "
    "perencanaan (planning), pengorganisasian (organizing), dan penggerakan (actuating). Menurut George R. Terry, "
    "pengendalian adalah proses menentukan apa yang harus dicapai (standar), mengevaluasi pelaksanaan kegiatan, "
    "serta melakukan tindakan perbaikan apabila pelaksanaan menyimpang dari rencana. Senada dengan itu, Sondang P. "
    "Siagian menjelaskan bahwa pengawasan dan pengendalian bertujuan menjamin seluruh kegiatan organisasi berjalan "
    "sesuai rencana yang telah ditetapkan sebelumnya."
)
add_body_paragraph(
    "Pada kasus PT Nusantara Niaga Sejahtera, fungsi perencanaan dan pengorganisasian sudah dijalankan, tetapi "
    "lemahnya fungsi pengendalian menyebabkan penyimpangan di lapangan tidak terdeteksi tepat waktu. Untuk mengatasi "
    "masalah tersebut, pimpinan perusahaan perlu menerapkan empat tahapan utama dalam proses pengendalian secara "
    "sistematis:"
)
add_body_paragraph(
    "a. Menetapkan Standar Pelaksanaan (Establishing Standards): Pimpinan harus menetapkan ukuran kinerja yang "
    "konkret sebagai acuan, seperti batas waktu pengiriman maksimal 1x24 jam setelah pesanan masuk serta batas "
    "toleransi selisih stok gudang sebesar 0% pada setiap pemeriksaan mingguan."
)
add_body_paragraph(
    "b. Mengukur Pelaksanaan Kegiatan (Measuring Performance): Pemeriksaan laporan yang semula dilakukan setiap "
    "akhir semester diubah menjadi pencatatan harian pada sistem administrasi gudang dan rekapitulasi mingguan oleh "
    "masing-masing kepala cabang."
)
add_body_paragraph(
    "c. Membandingkan Pelaksanaan dengan Standar (Comparing Performance with Standards): Setiap akhir minggu, "
    "pimpinan membandingkan realisasi waktu pengiriman dan data stok fisik dengan standar yang telah ditetapkan "
    "untuk mengidentifikasi ada tidaknya penyimpangan beserta faktor penyebabnya."
)
add_body_paragraph(
    "d. Melakukan Tindakan Korektif (Taking Corrective Action): Apabila ditemukan keterlambatan atau selisih stok, "
    "pimpinan segera mengambil langkah perbaikan, seperti menata ulang alur administrasi gudang, memberikan "
    "pembinaan kepada staf yang lalai, serta memperketat verifikasi dokumen keluar-masuk barang sebelum pengiriman "
    "dilakukan."
)

add_heading_section("4. Kesimpulan")
add_body_paragraph(
    "Fungsi pengendalian berperan vital dalam memastikan seluruh aktivitas administrasi tetap berjalan selaras "
    "dengan rencana dan standar organisasi. Permasalahan keterlambatan distribusi serta selisih stok barang pada "
    "PT Nusantara Niaga Sejahtera terjadi akibat ketiadaan standar pengawasan berkala dan lambatnya tindakan "
    "koreksi dari pimpinan. Melalui penerapan empat tahapan fungsi pengendalian—yaitu penetapan standar, pengukuran "
    "kinerja secara rutin, perbandingan hasil kerja dengan standar, serta pengambilan tindakan perbaikan—perusahaan "
    "dapat menekan tingkat kesalahan administrasi dan meningkatkan efektivitas operasional secara berkelanjutan."
)

doc.save("Studi_Kasus.docx")
