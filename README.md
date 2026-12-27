# Alih Aksara Cia-Cia

Kode sumber situs **[aksara.terus.in/cia-cia](https://aksara.terus.in/cia-cia/)**. Situs ini alat gratis untuk menulis bahasa Cia-Cia dengan Hangeul. Bahasa Cia-Cia dituturkan di sekitar Kota Baubau, Pulau Buton, Sulawesi Tenggara.

Sejak 2009 bahasa Cia-Cia diajarkan di sekolah dengan Hangeul, mengikuti buku *Bahasa Cia-Cia 1* (Hunminjeongeum Society, 2009). Hangeul ditulis per blok suku kata: huruf awal, vokal, lalu huruf akhir bila ada.

## Ejaan

| Bunyi | Ditulis | Contoh |
|---|---|---|
| p, t, k, c | huruf tegang ㅃ ㄸ ㄲ ㅉ | tolu 똘루 |
| b, d, g, j | ㅂ ㄷ ㄱ ㅈ | |
| bh, dh (implosif) | ㅍ ㅌ | |
| gh | ㅋ | ghua 쿠아 |
| w (dan v) | huruf kuno ㅸ (U+112B) | walu ᄫᅡᆯ루 |
| l di tengah kata | ditulis ganda: ㄹ akhir + ㄹ awal | pali 빨리 |
| l di awal kata | 을 + ㄹ | lima 을리마 |
| sengau sebelum konsonan | huruf akhir suku kata sebelumnya, atau 으 + huruf akhir di awal kata | ompulu 옴뿔루 |
| hamzah (') | ㅇ di awal suku kata | pa'a 빠아 |
| konsonan tanpa vokal | vokal kosong ㅡ | sabar 사바르 |

Semua contoh angka dan contoh kalimat buku itu di Wikipedia sudah dicocokkan dengan hasil alat ini. Ada satu perbedaan dari tabel Wikipedia. Di tabel itu, sengau ŋg dan ŋk ditulis dengan ㄴ. Di sini *ngk* ditulis dengan ㅇ akhir, sedangkan *nk* ditulis dengan ㄴ.

Arah sebaliknya (Hangeul ke Latin) ada yang hilang. Hamzah dan vokal biasa sama-sama ditulis ㅇ, jadi keduanya tidak bisa dibedakan. Huruf ㅸ selalu dibaca w.

## Fitur

- **Alih aksara**: ubah tulisan Latin ke Hangeul dan sebaliknya, dengan uraian tiap blok suku kata.
- **Editor gambar**: jadikan tulisan sebagai gambar untuk media sosial.
- **Dokumen**: tulis dokumen dalam Hangeul, sisipkan gambar, lalu cetak atau simpan PDF.
- **Kata-kata Buton**: kalimat buku pelajaran, angka, asal nama, kota, bahasa kerabat, dan makanan.

## Font

Hangeul ditampilkan dengan potongan font [Noto Sans KR](https://fonts.google.com/noto/specimen/Noto+Sans+KR) (© Adobe, SIL Open Font License 1.1). Font aslinya memuat semua blok Hangeul modern. Potongan ini dibuat lebih kecil, sekitar 83 KB per ketebalan.

Isi potongannya:
- hanya blok suku kata yang bisa muncul dalam ejaan Cia-Cia;
- jamo kompatibel;
- jamo penyambung yang dipakai untuk menyusun ㅸ beserta vokal dan huruf akhirnya (fitur OpenType `ljmo`, `vjmo`, dan `tjmo`).

Potongan ini dibuat oleh `_alat/buat-font.py` dengan fontTools:

```
python3 _alat/buat-font.py NotoSansKR[wght].ttf
```

## Cara kerja

Situs ini hanya berisi HTML, CSS, dan JavaScript biasa. Semua pengolahan teks terjadi di browser pengguna.

Mesin alih aksara ada di `transliterasi.js`, dengan fungsi berikut:
- `AksaraCiaCia.alihAksara(teks)`
- `AksaraCiaCia.analisis(teks)`
- `AksaraCiaCia.balik(hangeul)`

Halaman HTML-nya dibangun oleh skrip:
- `index.html` dibangun oleh `_alat/buat-cia.py` dari halaman [Alih Aksara Jawa](https://github.com/mahessassin/jawa).
- `dokumen/index.html` dibangun oleh `_alat/buat-dokumen.py` dari halaman Dokumen [Alih Aksara Kawi](https://github.com/mahessassin/kawi).

Kalau ingin mengubah halaman, ubah skrip pembangunnya, jangan berkas HTML-nya langsung.

## Sumber

- [Wikipedia: Cia-Cia language](https://en.wikipedia.org/wiki/Cia-Cia_language): tabel huruf, angka, dan contoh kalimat.
- John Wells, [Cia-Cia](http://phonetic-blog.blogspot.com/2009/10/cia-cia.html), John Wells's phonetic blog, 2009.
- Lee Ho-young, Hwang Hyo-sung, dan Abidin, *Bahasa Cia-Cia 1*, Hunminjeongeum Society, 2009.

## Lisensi

- **Kode program**: MIT
- **Materi dan tulisan**: CC BY-NC-SA 4.0
- **Font Noto Sans KR**: SIL Open Font License 1.1 (`fonts/OFL.txt`)

Rinciannya ada di [LICENSE](LICENSE).

Dibuat oleh **Mahesa Muhammad Elba**.
