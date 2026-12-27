# Bangun ~/alih-aksara-cia-cia/index.html dari halaman Jawa (mengikuti buat-bonda.py)
# Bahasa Cia-Cia ditulis dengan Hangeul (blok Hangul Unicode). Huruf kuno ᄫ ditulis dengan jamo penyambung
# dan ditampilkan dengan subset font Noto Sans KR yang mendukung Hangeul kuno.
import json, re, subprocess, html, os, math

SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-jawa', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'index.html')
MESIN = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'transliterasi.js'))
s = open(SUMBER).read()
s = re.sub(r'((?:fonts/[\w.-]+\.woff2|transliterasi\.js))\?v=[0-9a-f]+', r'\1', s)
# Buang bagian khusus Jawa (pangrangkep, tanda hiasan) yang ditandai JAWA-SAJA
s = re.sub(r'(?m)^[ \t]*(?:<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/)\n|<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/', '', s, flags=re.S)

def gy(*teks):
    js = 'const K=require(%s);console.log(JSON.stringify(%s.map(t=>K.alihAksara(t))))' % (json.dumps(MESIN), json.dumps(list(teks)))
    return json.loads(subprocess.check_output(['node', '-e', js]))

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:120])
    s = s.replace(a, b)

def potong(awal, akhir, baru, ikut_akhir=True):
    """Ganti dari awal sampai akhir (akhir ikut diganti bila ikut_akhir)."""
    global s
    i = s.index(awal); j = s.index(akhir, i)
    if ikut_akhir: j += len(akhir)
    s = s[:i] + baru + s[j:]

def lebar_em(t):
    # Blok Hangeul selebar 0,92 em; jamo vokal dan akhir penyambung (bagian dari blok ᄫ) tidak menambah lebar
    return sum(0 if 0x1161 <= ord(c) <= 0x11FF else .92 if (0xAC00 <= ord(c) <= 0xD7A3 or 0x1100 <= ord(c) <= 0x115F) else .3 if c == ' ' else .5 for c in t)

(SALAM, JUDUL, TERIMA, KATA_A, VOKAL_A, POLOS_A, TITIK_A, TANYA_A, GAMBAR_A) = gy(
    'Assalamualaikum', 'Cia-Cia', 'Terima kasih', 'Buton', 'Vokal', 'Konsonan', 'Aturan', 'Tanya jawab', 'Gambar')
C_TOLU, C_LIMA, C_PALI, C_OMPULU, C_WALU, C_TELEVISI, C_MOLENGO, C_ADI = gy(
    'tolu', 'lima', 'pali', 'ompulu', 'walu', 'televisi', 'molengo', 'Adi sering pali nononto televisi.')
C_PAA = gy("pa'a")[0]
KA = '찌'   # suku kata ci, ikon merek
LANG = 'cia-Hang'
AKSEN, AKSEN_GELAP = '#2d5aa8', '#a9c2f2'

# ---------------- Kepala dokumen ----------------
DESK = 'Ubah tulisan Latin bahasa Cia-Cia ke Hangeul secara langsung, mengikuti ejaan buku Bahasa Cia-Cia: huruf tegang, huruf kuno ᄫ, l ganda, dan uraian tiap blok suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
DESK_LAMA = 'Ubah tulisan Latin ke aksara Jawa (hanacaraka) secara langsung, lengkap dengan pasangan, sandhangan, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
s = s.replace(DESK_LAMA, DESK)
s = s.replace('Alih aksara Jawa · © 2026', 'Alih aksara Cia-Cia · © 2026')
rep('<title>Alih Aksara Jawa Online: Latin ke Aksara Jawa (Hanacaraka) dan Sebaliknya</title>',
    '<title>Alih Aksara Cia-Cia Online: Latin ke Hangeul Cia-Cia dan Sebaliknya</title>')
s = s.replace('Alih Aksara Jawa: Latin ⇄ aksara Jawa dengan pasangan', 'Alih Aksara Cia-Cia: Latin ⇄ Hangeul Cia-Cia')
s = s.replace('https://aksara.terus.in/jawa', 'https://aksara.terus.in/cia-cia')
s = s.replace("'aksara.terus.in/jawa'", "'aksara.terus.in/cia-cia'")
s = s.replace('aksara-jawa.png', 'aksara-cia-cia.png')
rep('content="#efe5d6" media', 'content="#eceef3" media')
rep('content="#1e1712" media', 'content="#0f1116" media')
rep('content="Alih aksara Jawa: tulisan ꦲꦏ꧀ꦱꦫ ꦗꦮ dan gambar keris"', 'content="Alih aksara Cia-Cia: papan nama bertulis Hangeul Cia-Cia"')
rep('<link rel="preload" href="fonts/NotoSansJavanese-Regular.woff2"', '<link rel="preload" href="fonts/NotoSansKR-CiaCia-Regular.woff2"')
potong('<meta name="claude:search" content="', '">',
       '<meta name="claude:search" content="Alat alih aksara Latin ke Hangeul untuk bahasa Cia-Cia di Baubau, Buton, Sulawesi Tenggara, dan sebaliknya, mengikuti ejaan buku Bahasa Cia-Cia 1 (Hunminjeongeum Society, 2009): p t k c ditulis dengan huruf tegang ㅃ ㄸ ㄲ ㅉ, w dengan huruf kuno ᄫ, l di tengah kata ditulis ganda, dan sengau sebagai huruf akhir. Ada uraian tiap blok suku kata, editor gambar, dokumen, serta kata-kata budaya Buton. Tampilannya berwarna biru laut, dengan papan nama bertulis Hangeul yang bergoyang mengikuti tetikus.">')
potong("@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Regular.woff2')", "U+A980-A9DF}\n@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Bold.woff2') format('woff2');font-weight:551 700;font-display:swap;unicode-range:U+20,U+A0,U+200C,U+200D,U+25CC,U+A980-A9DF}",
       "@font-face{font-family:'Aksara Cia-Cia';src:url('fonts/NotoSansKR-CiaCia-Regular.woff2') format('woff2');font-weight:400 550;font-display:swap;unicode-range:U+1100-11FF,U+3130-318F,U+AC00-D7A3}\n"
       "@font-face{font-family:'Aksara Cia-Cia';src:url('fonts/NotoSansKR-CiaCia-Bold.woff2') format('woff2');font-weight:551 900;font-display:swap;unicode-range:U+1100-11FF,U+3130-318F,U+AC00-D7A3}")
s = s.replace("'Aksara Jawa','Noto Sans Javanese'", "'Aksara Cia-Cia'")
s = s.replace('"Aksara Jawa"', '"Aksara Cia-Cia"')

# Palet: biru laut Buton, hijau perbukitan, papan nama biru
potong(' --hero:light-dark(#efe5d6,#1e1712);', ' --aks:light-dark(#3a2717,#f5ede3);',
       ' --hero:light-dark(#eceef3,#0f1116);--g1:light-dark(#9db6c4,#2f4a5a);--g2:light-dark(#b6cad5,#263e4c);--g3:light-dark(#cddbe3,#1e323e);--g4:light-dark(#e0e8ed,#172630);\n'
       f' --aksen:light-dark({AKSEN},{AKSEN_GELAP});\n'
       ' --lempeng-garis:light-dark(#ffffff,#c9d6ef);--lempeng-isi:light-dark(#2d5aa8,#1d3d78);--kilau:light-dark(#ffffff,#f7ecd2);--bulan:light-dark(#f6f7fa,#171a21);--aksen-ink:light-dark(#ffffff,#0b1730);\n'
       ' --kayu:light-dark(#7a4f2a,#8a6038);--kain-tinta:#ffffff;\n'
       ' --bg:light-dark(#f5f6f8,#0d0f13);--card:light-dark(#ffffff,#171a20);--ink:light-dark(#1a1d23,#e9ecf2);\n'
       ' --soft:light-dark(#5d636e,#a9afba);--line:light-dark(#dfe3ea,#2b313c);--hover:light-dark(#eef1f6,#1e232c);\n'
       ' --aks:light-dark(#1a1d23,#eef1f6);')
for a, b in [('#3a2717', '#1a1d23'), ('%233a2717', '%231a1d23'), ('#8b5a2b', AKSEN), ('#e0b787', AKSEN_GELAP),
             ('#6e4520', '#1d3d78'), ('#f8f1e6', '#f2f4f8')]:
    s = s.replace(a, b)
rep("soga: ['#ecd7b8', '#cfa676']", "pasir: ['#f1e8d4', '#d6c39a']")
rep("sogan: ['#5a3518', '#26140a']", "laut: ['#1d3d78', '#0b1730']")
s = s.replace(f"['{AKSEN}', 'soga']", f"['{AKSEN}', 'biru laut']").replace("['#1a1d23', 'cokelat sogan']", "['#1a1d23', 'hitam']")

# ---------------- Hero: papan nama bertulis Hangeul Cia-Cia ----------------
BILAH = re.search(r'<path id="bilah" d="([^"]+)"', s).group(1)
s = s.replace('.keris-svg', '.lempeng-svg').replace('--keris-garis', '--lempeng-garis').replace('--keris-isi', '--lempeng-isi')
rep('#keris{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 570px}',
    '#lempeng{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 46px}\n'
    '.lempeng-svg text{font-family:\'Aksara Cia-Cia\',sans-serif;fill:var(--kain-tinta)}\n.lempeng-svg text.lt{font:500 13px var(--sans);fill:var(--kain-tinta);opacity:.85}')
rep('.lempeng-svg{right:max(4vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:48vw}',
    '.lempeng-svg{right:max(3vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:50vw}')
rep('  .lempeng-svg{display:block;opacity:1;top:54px;right:-4px;height:196px;width:auto;max-width:none}',
    '  .lempeng-svg{display:block;opacity:1;top:52px;right:-18px;height:200px;width:auto;max-width:none}')

# Tulisan di papan, dari atas ke bawah: Hangeul besar, Latin kecil di bawahnya.
TEKS_KAIN = ['Cia-Cia', 'Baubau', 'Mahesa Muhammad Elba', 'Allah subhanahu wa taala']
BARIS = gy(*[t.replace('subhanahu', 'sub^hanahu') for t in TEKS_KAIN])
KAIN_Y = [236, 320, 404, 488]
X0, X1, Y0, Y1 = 130, 394, 130, 560
KAIN = f'M{X0 + 14},{Y0} L{X1 - 14},{Y0} Q{X1},{Y0} {X1},{Y0 + 14} L{X1},{Y1 - 14} Q{X1},{Y1} {X1 - 14},{Y1} L{X0 + 14},{Y1} Q{X0},{Y1} {X0},{Y1 - 14} L{X0},{Y0 + 14} Q{X0},{Y0} {X0 + 14},{Y0} Z'
LEBAR_TEKS = 220
tulisan = ''.join(
    f'<text x="262" y="{y}" text-anchor="middle" font-size="{min(40, LEBAR_TEKS / lebar_em(BARIS[k])):.1f}">{BARIS[k]}</text>'
    f'<text class="lt" x="262" y="{y + 26}" text-anchor="middle">{TEKS_KAIN[k]}</text>'
    for k, y in enumerate(KAIN_Y))
PUSTAKA = f'''  <svg class="lempeng-svg" viewBox="0 0 520 780" aria-hidden="true">
    <defs>
      <linearGradient id="kilau" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="140" y2="70" gradientTransform="translate(230 80)">
        <stop offset="0" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".42" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".5" style="stop-color:var(--kilau)" stop-opacity=".35"/>
        <stop offset=".58" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset="1" style="stop-color:var(--kilau)" stop-opacity="0"/>
      </linearGradient>
      <clipPath id="atap-klip"><path d="{KAIN}"/></clipPath>
      <!-- Bilah keris, dipakai pola "Keris" di editor gambar -->
      <path id="bilah" d="{BILAH}"/>
    </defs>
    <g class="lapis" data-d=".25"><circle cx="262" cy="360" r="236" fill="var(--bulan)"/></g>
    <g class="lapis" data-d=".6" fill="none" stroke="var(--g1)" stroke-width="1.5" stroke-linecap="round" opacity=".8">
      <!-- Laut Buton: ombak di kaki papan -->
      <path d="M-40,700 C40,690 90,712 160,700 S280,688 340,700 S460,712 560,700"/>
      <path d="M20,730 C90,722 140,740 210,730 S330,720 400,730 S500,740 580,730"/>
      <path d="M-40,180 C40,166 90,192 160,180 S280,166 340,180"/>
    </g>
    <g class="lapis" data-d="1">
      <!-- Papan nama tergantung pada palang kayu, seperti papan nama berhuruf Hangeul di Baubau. Tulisannya dalam
           Hangeul Cia-Cia dengan Latin di bawahnya: "Cia-Cia", "Baubau", nama pembuat "Mahesa Muhammad Elba",
           dan nama Allah Subhanahu wa Ta'ala. -->
      <g id="lempeng" role="presentation">
        <path d="M{X0 + 30},{Y0} L{X0 + 50},64 M{X1 - 30},{Y0} L{X1 - 50},64" stroke="var(--kayu)" stroke-width="3" fill="none" stroke-linecap="round" stroke-dasharray="7 4"/>
        <path d="{KAIN}" fill="var(--lempeng-isi)" stroke="var(--lempeng-isi)" stroke-width="2"/>
        <path d="{KAIN}" fill="none" stroke="var(--lempeng-garis)" stroke-width="3" transform="translate(262 345) scale(.95) translate(-262 -345)"/>
        <circle cx="{X0 + 30}" cy="{Y0 + 14}" r="5" fill="var(--lempeng-garis)"/><circle cx="{X1 - 30}" cy="{Y0 + 14}" r="5" fill="var(--lempeng-garis)"/>
        <g clip-path="url(#atap-klip)">{tulisan}
          <rect x="{X0 - 10}" y="{Y0 - 10}" width="{X1 - X0 + 20}" height="{Y1 - Y0 + 20}" fill="url(#kilau)" opacity=".9"/>
        </g>
        <path d="M150,62 L374,62" stroke="var(--kayu)" stroke-width="11" stroke-linecap="round"/>
        <path d="M262,62 L262,30" stroke="var(--kayu)" stroke-width="6" stroke-linecap="round"/>
      </g>
    </g>
  </svg>
'''
potong('  <svg class="keris-svg" viewBox="0 0 520 820" aria-hidden="true">', '  <svg class="gunung"', PUSTAKA + '  <svg class="gunung"')

# Interaksi hero
rep("  // Hero: keris memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)",
    "  // Hero: papan nama berayun dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)")
rep("  const keris = document.getElementById('keris');", "  const keris = document.getElementById('lempeng');")
rep("  // Klik keris: kilau menyapu bilah dari pangkal ke ujung", "  // Klik kain: kilau menyapu dari atas ke bawah")
rep("keris.style.transform = `rotate(${(cx * 6).toFixed(2)}deg)`;", "keris.style.transform = `rotate(${(cx * -3).toFixed(2)}deg)`;")
rep("sapu = (1 - (1 - p) ** 3) * 460;", "sapu = -60 + (1 - (1 - p) ** 3) * 680;")
rep("    l.value = 'Aksara Jawa';", "    l.value = 'Cia-Cia';")

# Nav dan judul
rep('<li class="basa"><a href="../sunda/" title="Alih aksara Sunda">Aksara Sunda</a></li>',
    '<li class="basa"><a href="../lontara/" title="Alih aksara Lontara">Aksara Lontara</a></li>')
rep('<a class="merek" href="#alat"><span class="aks" aria-hidden="true">ꦗ</span>Alih aksara Jawa</a>',
    f'<a class="merek" href="#alat"><span class="aks" aria-hidden="true">{KA}</span>Alih aksara Cia-Cia</a>')
rep('<li class="teks"><a href="#paribasan">Paribasan</a></li>', '<li class="teks"><a href="#kata-buton">Kata Buton</a></li>')
rep('<p class="salam"><span class="aks" lang="jv-Java">ꦱꦸꦒꦼꦁ ꦫꦮꦸꦃ</span> Sugeng rawuh</p>',
    f'<p class="salam"><span class="aks" lang="{LANG}">{SALAM}</span> Assalamualaikum</p>')
rep('<h1>Alih aksara <i>Jawa</i></h1>', '<h1>Alih aksara <i>Cia-Cia</i></h1>')
rep('<a href="#paribasan">Paribasan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../sunda/">Aksara Sunda</a>',
    '<a href="#kata-buton">Kata Buton</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../lontara/">Aksara Lontara</a>')
rep('<p class="lead">Ketik dalam huruf Latin, aksara Jawa langsung muncul, lengkap dengan pasangan dan sandhangan. Bisa juga sebaliknya, dari aksara ke Latin.</p>',
    '<p class="lead">Bahasa Cia-Cia dari Baubau, Buton, ditulis dengan Hangeul, aksara Korea. Ketik dalam huruf Latin, Hangeul langsung muncul per blok suku kata, mengikuti ejaan buku <i>Bahasa Cia-Cia</i>. Huruf w memakai <a href="#belum-unicode">huruf kuno ᄫ</a> yang butuh font khusus.</p>')
seg = json.loads(subprocess.check_output(['node', '-e', 'const K=require(%s);console.log(JSON.stringify(K.analisis("Cia-Cia").map(s=>[s.a,s.l])))' % json.dumps(MESIN)]))
spans = ''.join(f'<span data-l="{l}">{a}</span>' if l.strip() else ' ' for a, l in seg)
potong('<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Jawa di kotak Latin">', '</button>',
       f'<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Cia-Cia di kotak Latin">{spans}</button>')

# ---------------- Alat ----------------
potong('<button type="button" id="tik-swara-hp"', '</button>', '')
potong('        <button type="button" id="tik-swara"', '</button>\n', '')
rep('''<textarea id="latin" spellcheck="false" autocomplete="off">Sugeng rawuh ing tanah Jawa.
Alon-alon waton kelakon.</textarea>''',
    '''<textarea id="latin" spellcheck="false" autocomplete="off">Adi sering pali nononto televisi.
Amano nopo'ombae ia nanumonto televisi kolie nomolengo.</textarea>''')
rep('<button type="button" id="pb-acak" class="hanya-maju">Paribasan acak</button>', '<button type="button" id="pb-acak" class="hanya-maju">Kata acak</button>')
potong('      <p class="cat hanya-balik">Tempel tulisan aksara Jawa di sini.', '</p>\n      <p class="cat hanya-maju">',
       '      <p class="cat hanya-balik">Tempel tulisan Hangeul Cia-Cia. Awal kalimat otomatis diberi huruf kapital. Hamzah (\') tidak bisa dibedakan dari vokal biasa, dan ᄫ selalu dibaca w.</p>\n      <p class="cat hanya-maju">')
potong('<p class="cat hanya-maju">e = pepet', '</p>',
       f'<p class="cat hanya-maju">Hangeul ditulis per blok suku kata. <b>p t k c</b> memakai huruf tegang: <b>tolu</b> → <span class="aks">{C_TOLU}</span>. '
       f'<b>w</b> (juga v) memakai huruf kuno ᄫ: <b>walu</b> → <span class="aks">{C_WALU}</span>. <b>l</b> di tengah kata ditulis ganda: <b>pali</b> → <span class="aks">{C_PALI}</span>; di awal kata dengan 을: <b>lima</b> → <span class="aks">{C_LIMA}</span>. '
       f'Sengau sebelum konsonan menjadi huruf akhir: <b>ompulu</b> → <span class="aks">{C_OMPULU}</span>. Tulis <b>bh</b>, <b>dh</b>, dan <b>gh</b> untuk ㅍ, ㅌ, ㅋ, dan tanda petik untuk hamzah. Angka dan tanda baca tetap.</p>')
rep('<span id="lbl-kanan">Aksara Jawa</span> <span class="aks hanya-maju" aria-hidden="true">ꦲꦏ꧀ꦱꦫ ꦗꦮ</span>',
    f'<span id="lbl-kanan">Hangeul Cia-Cia</span> <span class="aks hanya-maju" aria-hidden="true">{JUDUL}</span>')
rep('<div class="seg hanya-maju" role="group" aria-label="Spasi antarkata">', '<div class="seg hanya-maju" role="group" aria-label="Spasi antarkata" style="display:none">')
rep('<div class="seg" role="group" aria-label="Spasi antarkata" id="g-spasi-baris">', '<div class="seg" role="group" aria-label="Spasi antarkata" id="g-spasi-baris" style="display:none">')
rep('<div id="hasil" class="aks" lang="jv-Java" aria-live="polite"></div>', f'<div id="hasil" class="aks" lang="{LANG}" aria-live="polite"></div>')
rep('<p><b>Mau menulis aksara Jawa di aplikasi lain?</b> Pasang font aksara Jawa, misalnya Noto Sans Javanese, agar pasangannya tampil seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Font Noto</a>',
    '<p><b>Mau menulis Hangeul Cia-Cia di aplikasi lain?</b> Hangeul ada di Unicode, jadi teksnya bisa disalin ke mana saja. Hanya huruf kuno ᄫ yang butuh font Hangeul kuno seperti Noto Sans KR; tanpa font itu ᄫ tampil terpisah dari vokalnya. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+KR">Font Noto Sans KR</a>')
rep("#tik-swara .aks{font-size:18px;line-height:1;margin-left:2px;color:var(--aksen)}\n", '')
rep(".swara-cepat{font-family:'Aksara Cia-Cia',sans-serif!important}\n", '')
rep('  #tik-e,#tik-swara,#hapus{display:none}\n  .swara-cepat{min-width:44px;padding:0 8px;font-size:18px}\n', '  #tik-e,#hapus{display:none}\n')
s = s.replace('Sorot atau sentuh suku kata untuk melihat cara membacanya.', 'Sorot atau sentuh huruf untuk melihat cara membacanya.')

# Skrip alat
rep("  const { alihAksara, analisis, balik, NGLEGENA } = window.AksaraJawa;",
    "  const { alihAksara, analisis, balik, blokKe } = window.AksaraCiaCia;")
s = s.replace("'aksj-'", "'akscia-'")
rep("encodeURIComponent('Alih aksara Jawa')", "encodeURIComponent('Alih aksara Cia-Cia')")
rep("$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Jawa';", "$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Hangeul Cia-Cia';")
rep("$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Jawa' : 'Tulisan Latin';", "$('lbl-kanan').textContent = a === 'maju' ? 'Hangeul Cia-Cia' : 'Tulisan Latin';")
rep("    hasil.lang = a === 'maju' ? 'jv-Java' : 'jv';\n    latin.lang = a === 'maju' ? 'jv' : 'jv-Java';",
    "    hasil.lang = a === 'maju' ? 'cia-Hang' : 'cia-Latn';\n    latin.lang = a === 'maju' ? 'cia-Latn' : 'cia-Hang';")
rep("  const CONTOH = ['Sugeng énjing', 'Yogyakarta', 'Surakarta', 'Semarang', 'sastra', 'kraton', 'Indonésia', 'Ajining dhiri dumunung ana ing lathi'];",
    "  const CONTOH = ['Cia-Cia', 'Baubau', 'Buton', 'Kasuami', 'Wolio', 'tolu', 'lima', 'ompulu', 'televisi', \"pa'a\"];")
rep("  setSpasi(ambil('spasi') === 'ya');", "  setSpasi(true);")

HURUF_JS = r'''  const tile = (aks, lat, nama, sisipan = lat) =>
    `<button type="button" class="tile" data-s="${sisipan}"><span class="aks">${aks}</span><b>${lat}</b>${nama ? `<small>${nama}</small>` : ''}</button>`;
  $('g-wyanjana').innerHTML = [['ㅏ', 'a'], ['ㅔ', 'e'], ['ㅣ', 'i'], ['ㅗ', 'o'], ['ㅜ', 'u'], ['ㅡ', '', 'konsonan tanpa vokal']].map(([a, l, n]) => tile(a, l || 'kosong', n || '', l)).join('');
  const KONS = [['ㄱ', 'g'], ['ㄲ', 'k', 'huruf tegang'], ['ㄴ', 'n'], ['ㄷ', 'd'], ['ㅌ', 'dh', 'implosif'], ['ㄸ', 't', 'huruf tegang'], ['ㄹ', 'r'], ['ㅋ', 'gh'], ['ㄹㄹ', 'l', 'ditulis ganda'],
    ['ㅁ', 'm'], ['ㅂ', 'b'], ['ㅸ', 'w', 'huruf kuno, juga v'], ['ㅍ', 'bh', 'implosif'], ['ㅃ', 'p', 'huruf tegang'], ['ㅅ', 's'], ['ㅇ', "'", 'hamzah'], ['ㅇ', 'ng', 'huruf akhir'], ['ㅈ', 'j'], ['ㅉ', 'c', 'huruf tegang'], ['ㅎ', 'h']];
  $('g-ngimbang').innerHTML = KONS.map(([a, l, n]) => tile(a, l, n || '')).join('');
  const ATURAN = [['lima', 'l di awal: 을 + ㄹ'], ['pali', 'l di tengah: ㄹ ganda'], ['ompulu', 'sengau jadi huruf akhir'], ['mbali', 'sengau di awal: 으'], ['molengo', 'ng di antara vokal'], ["pa'a", 'hamzah: ㅇ'], ['walu', 'ᄫ dengan huruf akhir'], ['sabar', 'r di akhir: 르']];
  $('g-sandhangan').innerHTML = ATURAN.map(([l, n]) => tile(alihAksara(l), l, n)).join('');
  document.querySelector('.ref').addEventListener('click', e => {
    const b = e.target.closest('.tile'); if (!b || !b.dataset.s) return;
    sisip(b.dataset.s);
  });
'''
potong("  const SANDHANGAN = [['ꦏꦶ', 'ki', 'wulu']", "    sisip((b.closest('#g-swara, #g-murda') ? '^' : '') + b.dataset.s);\n  });\n", HURUF_JS)
rep("$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font aksara Jawa agar pasangan tampil, atau pakai Buat gambar.' : 'Tersalin';",
    "$('status').textContent = arah === 'maju' ? 'Tersalin. Huruf ᄫ hanya tersusun rapi dengan font Hangeul kuno seperti Noto Sans KR, atau pakai Buat gambar.' : 'Tersalin';")
potong("  // Aksara gedhé:", "  // Tombol é di atas kotak", "  // Tombol é di atas kotak")

# ---------------- Kata-kata Buton (pengganti paribasan) ----------------
KATA_DATA = [
    {'l': 'Adi sering pali nononto televisi.',
     'a': 'Adi sering sekali menonton televisi. Kalimat pertama contoh bacaan dalam buku pelajaran Bahasa Cia-Cia 1 (2009), buku Hangeul Cia-Cia yang dipakai di sekolah.',
     's': 'Buku pelajaran'},
    {'l': "Dise, rua, tolu, pa'a, lima",
     'a': 'Satu, dua, tiga, empat, lima. Lima disebut juga rima di beberapa logat; dalam Hangeul l di awal kata ditulis 을 + ㄹ.',
     's': 'Angka'},
    {'l': 'Cia', 'a': 'Kata cia berarti "tidak". Dari kata ingkar inilah bahasa Cia-Cia mendapat namanya.',
     's': 'Asal nama'},
    {'l': 'Baubau', 'a': 'Kota di ujung selatan Pulau Buton, Sulawesi Tenggara. Sejak 2009 sekolah dasar di sini mengajarkan bahasa Cia-Cia dengan Hangeul, dan papan nama jalannya ada yang bertulis Hangeul.',
     's': 'Kota'},
    {'l': 'Wolio', 'a': 'Bahasa Kesultanan Buton, kerabat dekat bahasa Cia-Cia. Dulu ditulis dengan huruf Arab yang disebut Buri Wolio.',
     's': 'Bahasa kerabat'},
    {'l': 'Kasuami', 'a': 'Makanan pokok khas Buton dari singkong parut yang diperas lalu dikukus, biasanya berbentuk kerucut. Dimakan bersama ikan.',
     's': 'Makanan'},
]
for k in KATA_DATA:
    k['x'] = gy(k['l'])[0]
kartu = '\n'.join(
    f'''    <figure class="kutip" data-i="{i}">
      <blockquote><p class="aks" lang="{LANG}">{html.escape(k['x'])}</p><p class="l" lang="cia-Latn">{html.escape(k['l'])}</p></blockquote>
      <p class="arti">{html.escape(k['a'])}</p>
      <figcaption>{html.escape(k['s'])}</figcaption>
      <div class="row"><button type="button" data-aksi="tulis">Tulis di alat</button><button type="button" data-aksi="gambar">Jadikan gambar</button></div>
    </figure>''' for i, k in enumerate(KATA_DATA))
KATA_HTML = f'''<section class="kt" id="kata-buton"><div class="wrap">
  <div class="pb-kepala">
    <p class="kicker"><span class="aks" aria-hidden="true">{KATA_A}</span> Buton</p>
    <h2>Kata-kata Buton</h2>
    <p class="isi">Kalimat buku pelajaran, angka, asal nama, kota, bahasa kerabat, dan makanan dari Buton, ditulis dalam Hangeul Cia-Cia. Klik <b>Tulis di alat</b> untuk melihat uraian tiap blok suku katanya.</p>
  </div>
  <div class="kutip-daftar">
{kartu}
  </div>
</div></section>'''
potong('<section class="pb" id="paribasan"><div class="wrap">', '</div></section>', KATA_HTML)

KATA_CSS = '''
/* Kata-kata Buton */
.kt{padding:clamp(56px,8vw,96px) 0 clamp(24px,4vw,40px)}
.kutip-daftar{columns:3 300px;column-gap:16px;margin-top:28px}
.kutip{margin:0 0 16px;break-inside:avoid;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px 22px 18px;display:flex;flex-direction:column;gap:10px}
.kutip blockquote{margin:0}
.kutip .aks{font-size:30px;line-height:1.6;color:var(--aks);margin:0;overflow-wrap:anywhere}
.kutip .l{font:italic 400 19px/1.45 var(--serif);color:var(--ink);margin:6px 0 0}
.kutip .arti{margin:0;color:var(--soft);font-size:15px}
.kutip figcaption{font-size:13px;color:var(--aksen);font-weight:600}
.kutip .row{margin-top:auto;padding-top:6px}
'''
rep('/* Arah & uraian */', KATA_CSS + '\n/* Arah & uraian */')

KATA_JS = '''<script>
{
  // Kata-kata Buton: tulis ke alat atau jadikan gambar
  const $ = id => document.getElementById(id);
  const DATA = %s;
  const isi = t => { const l = $('latin'); if ($('arah-balik').getAttribute('aria-pressed') === 'true') $('arah-maju').click(); l.value = t; l.dispatchEvent(new Event('input', { bubbles: true })); };
  document.querySelector('.kutip-daftar').addEventListener('click', e => {
    const b = e.target.closest('button[data-aksi]'); if (!b) return;
    const t = DATA[b.closest('.kutip').dataset.i];
    if (b.dataset.aksi === 'tulis') { isi(t); $('alat').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    else { window.editorAksara?.muat(t, { pasangan: true, spasi: true }); $('gambar').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
  // Tombol "Kata acak" di alat alih aksara
  $('pb-acak').addEventListener('click', () => isi(DATA[Math.floor(Math.random() * DATA.length)]));
}
</script>''' % json.dumps([k['l'] for k in KATA_DATA], ensure_ascii=False)
potong('<script>\n{\n  // Lorem ipsum paribasan Jawa', '</script>', KATA_JS)

# ---------------- Huruf ----------------
HURUF_HTML = f'''<section class="ref" id="huruf"><div class="wrap">
  <div class="judul">
    <h2>Huruf Hangeul Cia-Cia</h2>
    <span class="aks" aria-hidden="true">{JUDUL}</span>
    <p class="cat">Klik huruf untuk menambahkannya ke kotak Latin.</p>
    <p class="cat">Hangeul ditulis per blok suku kata: huruf awal, vokal, lalu huruf akhir bila ada. Huruf dan ejaannya mengikuti tabel Cia-Cia di Wikipedia dan contoh kalimat buku <i>Bahasa Cia-Cia 1</i> (Hunminjeongeum Society, 2009).</p>
  </div>
  <h3>Huruf vokal <span class="aks" aria-hidden="true">{VOKAL_A}</span><small>5 vokal, ditambah ㅡ sebagai vokal kosong</small></h3>
  <div class="grid" id="g-wyanjana"></div>
  <h3>Huruf konsonan <span class="aks" aria-hidden="true">{POLOS_A}</span><small>p t k c memakai huruf tegang; w memakai huruf kuno ㅸ</small></h3>
  <div class="grid" id="g-ngimbang"></div>
  <h3>Aturan khusus <span class="aks" aria-hidden="true">{TITIK_A}</span><small>l ganda, sengau, hamzah, dan konsonan tanpa vokal</small></h3>
  <div class="grid" id="g-sandhangan"></div>
</div></section>'''
potong('<section class="ref" id="huruf"><div class="wrap">', '</div></section>', HURUF_HTML)

# ---------------- Tanya jawab ----------------
A_ = lambda t: f'<span class="aks" lang="{LANG}">{t}</span>'
SUMBER_HTML = ('Sumber: <a href="https://en.wikipedia.org/wiki/Cia-Cia_language">Wikipedia: Cia-Cia language</a> (tabel huruf dan contoh angka); '
               'John Wells, <a href="http://phonetic-blog.blogspot.com/2009/10/cia-cia.html">Cia-Cia</a>, John Wells\'s phonetic blog, 2009; '
               'Lee Ho-young, Hwang Hyo-sung, dan Abidin, <i>Bahasa Cia-Cia 1</i>, Hunminjeongeum Society, 2009 (contoh kalimat).')
FAQ = [
    ('Kenapa bahasa Cia-Cia ditulis dengan Hangeul?',
     'Bahasa Cia-Cia dituturkan sekitar 105 ribu orang di sekitar Kota Baubau, ujung selatan Pulau Buton, Sulawesi Tenggara. Pada 2008 Hunminjeongeum Society dari Korea Selatan bekerja sama dengan Pemerintah Kota Baubau, dan sejak 2009 bahasa Cia-Cia diajarkan di sekolah dasar dengan Hangeul, aksara Korea. Huruf Latin tetap dipakai; Hangeul terutama dipakai di sekolah dan papan nama di dua kecamatan.',
     'Bahasa Cia-Cia dituturkan sekitar 105 ribu orang di sekitar Kota <b>Baubau</b>, ujung selatan Pulau Buton, Sulawesi Tenggara. Pada 2008 <b>Hunminjeongeum Society</b> dari Korea Selatan bekerja sama dengan Pemerintah Kota Baubau, dan sejak 2009 bahasa Cia-Cia diajarkan di sekolah dasar dengan <b>Hangeul</b>, aksara Korea. Huruf Latin tetap dipakai; Hangeul terutama dipakai di sekolah dan papan nama di dua kecamatan.'),
    ('Kenapa huruf ᄫ tampil terpisah dari vokalnya?',
     'Hangeul sudah ada di Unicode, jadi teks Hangeul Cia-Cia bisa disalin ke mana saja. Hanya huruf w, yaitu huruf kuno ᄫ (U+112B), yang tidak dipakai lagi dalam bahasa Korea modern. Huruf ini disusun dari huruf awal, vokal, dan huruf akhir yang terpisah, dan baru tampil sebagai satu blok bila fontnya mendukung Hangeul kuno, seperti Noto Sans KR atau Source Han Sans. Situs ini memakai potongan font Noto Sans KR. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar.',
     'Hangeul sudah ada di <b>Unicode</b>, jadi teks Hangeul Cia-Cia bisa disalin ke mana saja. Hanya huruf w, yaitu huruf kuno <span class="aks">ᄫ</span> (U+112B), yang tidak dipakai lagi dalam bahasa Korea modern. Huruf ini disusun dari huruf awal, vokal, dan huruf akhir yang terpisah, dan baru tampil sebagai satu blok bila fontnya mendukung Hangeul kuno, seperti <a href="https://fonts.google.com/noto/specimen/Noto+Sans+KR">Noto Sans KR</a> atau Source Han Sans. Situs ini memakai potongan font Noto Sans KR. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan <a href="#gambar">editor gambar</a>.'),
    ('Bagaimana ejaan Hangeul Cia-Cia?',
     'Konsonan p, t, k, c ditulis dengan huruf tegang ㅃ ㄸ ㄲ ㅉ, sedangkan b, d, g, j dengan ㅂ ㄷ ㄱ ㅈ. Implosif bh dan dh ditulis ㅍ dan ㅌ, gh ditulis ㅋ, dan w ditulis dengan huruf kuno ᄫ. r ditulis satu ㄹ, sedangkan l di tengah kata ditulis ganda: ㄹ di akhir suku kata sebelumnya dan ㄹ di awal suku kata berikutnya. l di awal kata ditulis 을 lalu ㄹ. Sengau sebelum konsonan (mp, mb, nt, nd, ngk) menjadi huruf akhir suku kata sebelumnya, atau ditulis dengan 으 di awal kata.',
     f'Konsonan p, t, k, c ditulis dengan <b>huruf tegang</b> ㅃ ㄸ ㄲ ㅉ: <i>tolu</i> {A_(C_TOLU)}. b, d, g, j ditulis ㅂ ㄷ ㄱ ㅈ. Implosif bh dan dh ditulis ㅍ dan ㅌ, gh ditulis ㅋ, dan w ditulis dengan huruf kuno ᄫ: <i>walu</i> {A_(C_WALU)}. r ditulis satu ㄹ, sedangkan <b>l di tengah kata ditulis ganda</b>: <i>pali</i> {A_(C_PALI)}. l di awal kata ditulis 을 lalu ㄹ: <i>lima</i> {A_(C_LIMA)}. Sengau sebelum konsonan menjadi huruf akhir suku kata sebelumnya: <i>ompulu</i> {A_(C_OMPULU)}.'),
    ('Bagaimana menulis hamzah dan ng?',
     "Hamzah atau bunyi sentak ditulis dengan tanda petik, misalnya pa'a, dan menjadi ㅇ di awal suku kata. ng di antara dua vokal ditulis ㅇ di akhir suku kata, lalu suku berikutnya diawali ㅇ: molengo menjadi 몰렝오. Tabel di Wikipedia menulis sengau ŋg dan ŋk dengan ㄴ (은ㄱ, 은ㄲ); di situs ini ketik nk atau ng sesuai yang diinginkan, karena ngk ditulis dengan ㅇ.",
     f"Hamzah atau bunyi sentak ditulis dengan tanda petik, misalnya <i>pa'a</i> {A_(C_PAA)}, dan menjadi ㅇ di awal suku kata. ng di antara dua vokal ditulis ㅇ di akhir suku kata, lalu suku berikutnya diawali ㅇ: <i>molengo</i> {A_(C_MOLENGO)}. Tabel di Wikipedia menulis sengau ŋg dan ŋk dengan ㄴ (은ㄱ, 은ㄲ); di situs ini ketik <b>nk</b> untuk ㄴ atau <b>ngk</b> untuk ㅇ."),
    ('Apakah hasil Hangeul ke Latin selalu tepat?',
     "Hampir selalu, tetapi ada yang hilang. Hamzah tidak bisa dibedakan dari vokal biasa karena keduanya ditulis ㅇ, jadi pa'a terbaca paa. Huruf ᄫ selalu dibaca w, karena v juga ditulis dengan ᄫ. Huruf f, z, q, dan x dari kata serapan ditulis p, j, k, dan ks.",
     f"Hampir selalu, tetapi ada yang hilang. Hamzah tidak bisa dibedakan dari vokal biasa karena keduanya ditulis ㅇ, jadi <i>pa'a</i> terbaca <i>paa</i>. Huruf ᄫ selalu dibaca w, karena v juga ditulis dengan ᄫ: <i>televisi</i> {A_(C_TELEVISI)}. Huruf f, z, q, dan x dari kata serapan ditulis p, j, k, dan ks."),
    ('Dari mana ejaan di situs ini?',
     'Ejaan mengikuti tabel huruf Cia-Cia di Wikipedia, yang mengutip Wall Street Journal, catatan John Wells, dan buku Bahasa Cia-Cia 1 (Hunminjeongeum Society, 2009). Semua contoh angka dan contoh kalimat buku itu di Wikipedia sudah dicocokkan dengan hasil alat ini. Hangeul ditampilkan dengan potongan font Noto Sans KR (SIL Open Font License 1.1).',
     'Ejaan mengikuti tabel huruf Cia-Cia di Wikipedia, yang mengutip Wall Street Journal, catatan John Wells, dan buku <i>Bahasa Cia-Cia 1</i> (Hunminjeongeum Society, 2009). Semua contoh angka dan contoh kalimat buku itu di Wikipedia sudah dicocokkan dengan hasil alat ini. Hangeul ditampilkan dengan potongan font Noto Sans KR (SIL Open Font License 1.1).<br><small>' + SUMBER_HTML + '</small>'),
    ('Apakah alih aksara Cia-Cia ini gratis dan aman?',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.'),
]
AKSARA_LAIN = [('sunda', 'Sunda'), ('jawa', 'Jawa'), ('kawi', 'Kawi'), ('bali', 'Bali'), ('batak', 'Batak'), ('rejang', 'Rejang'), ('lontara', 'Lontara'),
               ('burung', 'Burung'), ('jawi', 'Jawi'), ('minang', 'Minangkabau'), ('pallawa', 'Pallawa'), ('incung', 'Incung'), ('bima', 'Bima'),
               ('kanayatn', 'Kanayatn'), ('bilang', 'Bilang-bilang'), ('sumbawa', 'Sumbawa'), ('sunda-kuno', 'Sunda Kuno'), ('lota', 'Lota'),
               ('gayo', 'Gayo'), ('alifuru', 'Alifuru'), ('iban', 'Iban'), ('lampung', 'Lampung'), ('malesung', 'Malesung'), ('bonda', 'Bonda')]
FONT_LAIN = 'Sunda Pasangan, Tambo Alam, Yupa, Tanjung Tanah, Sangaji Kai, Adil Talino, Elong Maliung, Lawas, Pakuan, Kelimutu, Lut Tawar, Nunusaku, Batang Ai, Pesagi, Pinawetengan, dan Lombongo'
PEMBUAT_TANYA = 'Siapa yang membuat alih aksara Cia-Cia ini?'
PEMBUAT_TEKS = ('Situs ini dibuat oleh Mahesa Muhammad Elba, yang juga membuat alih aksara ' + ', '.join(n for _, n in AKSARA_LAIN[:-1]) + ', dan ' + AKSARA_LAIN[-1][1] + ', '
                'serta font ' + FONT_LAIN + '.')

daftar = []
for i, (q, _, h) in enumerate(FAQ):
    idnya = ' id="belum-unicode"' if i == 1 else ''
    daftar.append(f'''    <details{idnya}{' open' if i in (0, 1, 2) else ''}>
      <summary><h3>{q}</h3></summary>
      <p>{h}</p>
    </details>''')
lama_pembuat = re.search(r'    <details>\n      <summary><h3>Siapa yang membuat alih aksara Jawa ini\?</h3></summary>.*?</details>', s, re.S).group(0)
baru_pembuat = lama_pembuat.replace('Siapa yang membuat alih aksara Jawa ini?', PEMBUAT_TANYA).replace(
    'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di',
    'yang juga membuat alih aksara ' + ', '.join(f'<a href="../{k}/">{n}</a>' for k, n in AKSARA_LAIN[:-1]) + f', dan <a href="../{AKSARA_LAIN[-1][0]}/">{AKSARA_LAIN[-1][1]}</a>, serta font')
assert baru_pembuat != lama_pembuat
TANYA_HTML = f'''<section class="tanya" id="tanya"><div class="wrap">
  <div class="judul">
    <h2>Tanya jawab seputar Hangeul Cia-Cia</h2>
    <span class="aks" aria-hidden="true">{TANYA_A}</span>
  </div>
  <div class="daftar-tanya">
{chr(10).join(daftar)}
{baru_pembuat}
  </div>
</div></section>'''
potong('<section class="tanya" id="tanya"><div class="wrap">', '</div></section>', TANYA_HTML)
rep('</body>', '''<script>
{
  const buka = () => { if (location.hash === '#belum-unicode') document.getElementById('belum-unicode').open = true; };
  addEventListener('hashchange', buka); buka();
  document.addEventListener('click', e => { if (e.target.closest('a[href="#belum-unicode"]')) document.getElementById('belum-unicode').open = true; });
}
</script>
</body>''')

# JSON-LD
ld_awal = s.index('<script type="application/ld+json">') + len('<script type="application/ld+json">')
ld_akhir = s.index('</script>', ld_awal)
ld = json.loads(s[ld_awal:ld_akhir])
for node in ld['@graph']:
    if node['@type'] == 'Person':
        node['url'] = 'https://aksara.terus.in/cia-cia/'; node['image'] = 'https://aksara.terus.in/cia-cia/ikon/mahesa.jpg'
    if node['@type'] == 'WebApplication':
        node['@id'] = 'https://aksara.terus.in/cia-cia/#aplikasi'; node['name'] = 'Alih Aksara Cia-Cia'
        node['url'] = 'https://aksara.terus.in/cia-cia/'; node['description'] = DESK; node['image'] = 'https://aksara.terus.in/cia-cia/og.png'
        node['featureList'] = ['Alih aksara Latin ke Hangeul Cia-Cia', 'Alih aksara Hangeul Cia-Cia ke Latin', 'Ejaan buku Bahasa Cia-Cia: huruf tegang, huruf kuno ᄫ, l ganda',
                               'Uraian tiap blok suku kata', 'Editor gambar Hangeul Cia-Cia', 'Kata-kata budaya Buton']
    if node['@type'] == 'FAQPage':
        node['@id'] = 'https://aksara.terus.in/cia-cia/#tanya'
        node['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t, _ in FAQ] + [
            {'@type': 'Question', 'name': PEMBUAT_TANYA, 'acceptedAnswer': {'@type': 'Answer', 'text': PEMBUAT_TEKS}}]
s = s[:ld_awal] + '\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n' + s[ld_akhir:]

# ---------------- Footer ----------------
rep('<div class="pamit aks" lang="jv-Java">ꦩꦠꦸꦂ ꦤꦸꦮꦸꦤ꧀<small>Matur nuwun</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>',
    f'<div class="pamit aks" lang="{LANG}">{TERIMA}<small>Terima kasih</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>')
rep('Aksara Jawa di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Noto Sans Javanese</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka <a href="../sunda/">alih aksara Sunda</a>, <a href="../kawi/">alih aksara Kawi</a>, <a href="../bali/">alih aksara Bali</a>, <a href="../batak/">alih aksara Batak</a>, <a href="../rejang/">alih aksara Rejang</a>, <a href="../lontara/">alih aksara Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.',
    'Hangeul di halaman ini ditampilkan dengan potongan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+KR">Noto Sans KR</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka alih aksara <a href="../bonda/">Bonda</a>, <a href="../malesung/">Malesung</a>, <a href="../lontara/">Lontara</a>, <a href="../bilang/">Bilang-bilang</a>, <a href="../burung/">Burung</a>, <a href="../jawi/">Jawi</a>, <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.')
rep('<small class="kredit">Font Noto Sans Javanese © The Noto Project Authors, SIL Open Font License 1.1.</small>',
    '<small class="kredit">Font Noto Sans KR © 2014–2021 Adobe, SIL Open Font License 1.1.</small>')
s = s.replace('Tulis%20aksara%20Jawa%20lengkap%20dengan%20pasangannya', 'Tulis%20bahasa%20Cia-Cia%20dengan%20Hangeul')
s = s.replace('aksara.terus.in%2Fjawa%2F', 'aksara.terus.in%2Fcia-cia%2F')

# ---------------- Editor gambar ----------------
s = s.replace('AksaraJawa', 'AksaraCiaCia')
rep('<p class="isi">Teks yang disalin ke WhatsApp atau Instagram biasanya kehilangan pasangannya.', '<p class="isi">Di WhatsApp atau Instagram, huruf kuno ᄫ bisa tampil terpisah dari vokalnya. Agar tetap rapi,')
rep('Agar tetap rapi, Jadikan gambar saja:', 'Agar tetap rapi, jadikan gambar:')
rep("garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: r.t.replace(/\\^/g, ''), font: huruf(r) })),",
    "garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: AksaraCiaCia.latinRapi(r.t), font: huruf(r) })),")
rep("src: 'Sugeng rawuh', jenis: 'aksara'", "src: 'Cia-Cia', jenis: 'aksara'")
rep("st.lapis.push(lapisBaru({ src: 'Sugeng rawuh',", "st.lapis.push(lapisBaru({ src: 'Baubau',")
rep("lapisBaru({ src: 'Alon-alon\\nwaton kelakon.', jenis: 'dua', ukuran: 96, ukuranLatin: 34, y: .46 })",
    "lapisBaru({ src: 'Kasuami', jenis: 'dua', ukuran: 96, ukuranLatin: 34, y: .46 })")
rep("pasangan: true, spasi: false, manual: false", "pasangan: true, spasi: true, manual: false")
rep("  const HURUF_POLA = 'ꦲꦤꦕꦫꦏꦢꦠꦱꦮꦭꦥꦝꦗꦪꦚꦩꦒꦧꦛꦔ';", "  const HURUF_POLA = '가나다라마바사아자하까따빠찌';")
s = s.replace("measureText('ꦗ')", f"measureText('{KA}')").replace("ctx.fillText('ꦗ',", f"ctx.fillText('{KA}',")
rep("const KETERANGAN = 'Ditulis dengan aksara Jawa di aksara.terus.in/jawa';", "const KETERANGAN = 'Ditulis dengan Hangeul Cia-Cia di aksara.terus.in/cia-cia';")
rep("document.fonts.load('400 100px \"Aksara Cia-Cia\"', 'ꦗꦮ'),", f"document.fonts.load('400 100px \"Aksara Cia-Cia\"', '{KA}ᄫᅡᆯ'),")
rep("document.fonts.load('700 100px \"Aksara Cia-Cia\"', 'ꦗ'),", f"document.fonts.load('700 100px \"Aksara Cia-Cia\"', '{KA}ᄫᅡᆯ'),")
rep('<button type="button" id="g-tik-swara" class="aks" title="Aksara murda/swara untuk kata ini" aria-label="Tulis kata ini dengan aksara murda atau swara">ꦄ</button>', '')
potong("  $('g-tik-swara').addEventListener('click',", "\n", '')

# Sisa: judul, teks umum
s = s.replace('Alih aksara Jawa', 'Alih aksara Cia-Cia').replace('alih aksara Jawa ini', 'alih aksara Cia-Cia ini')
s = s.replace('* https://aksara.terus.in/jawa', '* https://aksara.terus.in/cia-cia')
s = s.replace('aksara Jawa', 'Hangeul Cia-Cia').replace('Aksara Jawa', 'Hangeul Cia-Cia')
s = s.replace('lang="jv-Java"', f'lang="{LANG}"')

# Pemenggalan baris di editor (tulisan selalu berspasi, jadi aturan suku kata tidak terpakai)
rep('const LEKAT = /[\\uA9C0\\u{11F42}\\u{11F02}]/u;', 'const LEKAT = /(?!)/u;')
rep('&& !LEKAT.test(akhir)) kata.push(', '&& !LEKAT.test(g)) kata.push(')

rep('<span class="aks" aria-hidden="true">ꦒꦩ꧀ꦧꦂ</span> Bagikan ke media sosial', f'<span class="aks" aria-hidden="true">{GAMBAR_A}</span> Bagikan ke media sosial')
rep("'%cꦲꦏ꧀ꦱꦫ ꦗꦮ%c", f"'%c{JUDUL}%c")
rep('/* Paribasan */', '/* Kepala bagian kata Buton */')
sisa = re.findall('[ꦀ-꧟]+', s)
assert not sisa, ('masih ada aksara Jawa', sisa[:10])
import motif
rep('h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}',
    'h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}\nh3 .aks{flex-shrink:0}\n@media (max-width:640px){h3:has(small){flex-wrap:wrap;row-gap:4px}h3 small{flex-basis:100%;margin-left:0}}')
s = motif.pasang(s, 'ciacia', '#1a1d23')
rep('.lead{', '.lead a{color:var(--aksen)}\n#tik-e,#tik-e-hp{display:none!important}\n.aks,[lang="cia-Hang"]{word-break:keep-all}\n.lead{')
SISA = r'AksaraBonda|Lombongo-|aksara\.terus\.in/bonda|E2B0-E2CF|karawo|Karawo|Gorontalo|Suwawa|swu'
assert not re.search(SISA, s), ('sisa Bonda', re.findall('.{40}(?:' + SISA + ').{20}', s)[:5])
# ᄫ yang berdiri sendiri (bukan bagian blok) ditulis dengan jamo kompatibel ㅸ agar tampil utuh
s = re.sub('\u112B(?![\u1161-\u11A7])', '\u3178', s)
# Kalimat pembuat diseragamkan: tidak mendaftar aksara satu per satu agar tidak usang setiap ada aksara baru
def _seragam_pembuat(s):
    import re as _re
    return _re.sub(r'yang juga membuat .*?\.(?=[\s"<])', lambda m: ('yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di <a href="/">aksara.terus.in</a>.' if '<' in m.group(0) else 'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di aksara.terus.in.'), s)

# Tautan ke halaman Belajar
rep('<li class="teks"><a href="dokumen/">Dokumen</a></li>', '<li class="teks"><a href="dokumen/">Dokumen</a></li><li class="teks"><a href="belajar/">Belajar</a></li>')
rep('<a href="#tanya">Tanya jawab</a><a class="ganti-basa"', '<a href="#tanya">Tanya jawab</a><a href="belajar/">Belajar</a><a class="ganti-basa"')
rep('Klik huruf untuk menambahkannya ke kotak Latin.</p>', 'Klik huruf untuk menambahkannya ke kotak Latin.</p>' + '\n    <p class="cat">Ingin belajar dari dasar? Ikuti <a href="belajar/">4 pelajaran Hangeul Cia-Cia</a>, lengkap dengan latihan.</p>')
s = _seragam_pembuat(s)
open(TUJUAN, 'w').write(s)
import versi
versi.pasang()
print('selesai', len(s))
