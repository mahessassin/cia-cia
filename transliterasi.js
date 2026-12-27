/*!
 * Alih aksara Cia-Cia: mesin alih aksara Latin ⇄ Hangeul untuk bahasa Cia-Cia
 * © 2026 Mahesa Muhammad Elba
 * https://aksara.terus.in/cia-cia
 */
// Bahasa Cia-Cia (Buton Selatan, sekitar Baubau, Sulawesi Tenggara) sejak 2009 diajarkan di sekolah dengan Hangeul,
// aksara Korea, mengikuti buku "Bahasa Cia-Cia 1" (Hunminjeongeum Society, 2009). Hangeul ditulis per blok suku kata:
// konsonan awal + vokal + konsonan akhir (bila ada).
// Aturan ejaan yang dipakai di sini (dari tabel di Wikipedia dan contoh kalimat buku itu):
// - p t k c ditulis dengan huruf tegang ㅃ ㄸ ㄲ ㅉ; b d g j dengan ㅂ ㄷ ㄱ ㅈ; bh dh (implosif) dengan ㅍ ㅌ;
//   gh dengan ㅋ; w/v dengan huruf kuno ᄫ; tanda hamzah (') dan vokal di awal suku kata dengan ㅇ.
// - l di tengah kata ditulis ganda (ㄹ akhir + ㄹ awal): pali → 빨리. l di awal kata: 을 + ㄹ: lima → 을리마.
// - m, n, ng, l yang tidak diikuti vokal menjadi konsonan akhir suku kata sebelumnya: ompulu → 옴뿔루.
//   Di awal kata ditulis dengan 으: mbali → 음바리. ng di antara vokal: ㅇ akhir + ㅇ awal: molengo → 몰렝오.
// - Konsonan lain yang tidak diikuti vokal ditulis dengan vokal kosong ㅡ: r di akhir → 르.
(function (root) {
  // Indeks huruf awal (choseong), vokal (jungseong), dan huruf akhir (jongseong) Unicode
  const AWAL = { g: 0, k: 1, n: 2, d: 3, t: 4, r: 5, m: 6, b: 7, p: 8, s: 9, "'": 11, j: 12, c: 13, gh: 15, dh: 16, bh: 17, h: 18, w: 'ᄫ' };
  const VOKAL = { a: 0, e: 5, o: 8, u: 13, i: 20, ya: 2, ye: 7, yo: 12, yu: 17, yi: 20, '': 18 };
  const AKHIR = { n: 4, l: 8, m: 16, ng: 21 };
  const SERAPAN = { v: 'w', f: 'p', z: 'j', q: 'k', x: 'ks' };
  const NAMA_JAMO = { g: 'ㄱ', k: 'ㄲ', n: 'ㄴ', d: 'ㄷ', t: 'ㄸ', r: 'ㄹ', m: 'ㅁ', b: 'ㅂ', p: 'ㅃ', s: 'ㅅ', "'": 'ㅇ', j: 'ㅈ', c: 'ㅉ', gh: 'ㅋ', dh: 'ㅌ', bh: 'ㅍ', h: 'ㅎ', w: 'ᄫ' };

  function blokKe(L, V, T) {
    const t = T == null ? 0 : AKHIR[T];
    if (L === 'ᄫ') return '\u112B' + String.fromCharCode(0x1161 + V) + (t ? String.fromCharCode(0x11A7 + t) : '');
    return String.fromCharCode(0xAC00 + (L * 21 + V) * 28 + t);
  }

  function siapkan(teks) {
    return String(teks).normalize('NFC')
      .replace(/[éèêëēĕə]/g, 'e').replace(/[ÉÈÊËĒĔƏ]/g, 'E')
      .replace(/[ôōòóö]/g, 'o').replace(/[ÔŌÒÓÖ]/g, 'O').replace(/[āàâá]/g, 'a').replace(/[ĀÀÂÁ]/g, 'A')
      .replace(/[īìîí]/g, 'i').replace(/[ĪÌÎÍ]/g, 'I').replace(/[ūùûúü]/g, 'u').replace(/[ŪÙÛÚÜ]/g, 'U')
      .replace(/ŋ/g, 'ng').replace(/Ŋ/g, 'Ng').replace(/[’‘`ʼ]/g, "'");
  }
  const latinRapi = t => t.replace(/\^/g, '');

  // Pecah satu kata Latin menjadi bunyi: [{j: 'V'|'K', b: bunyi, l: tulisan asli}]
  const BUNYI = /bh|dh|gh|ng|ya|ye|yo|yu|yi|[aeiou]|[bcdghjklmnprstw']|[vfzqx]|y/gi;
  function bunyiKata(kata) {
    const out = [];
    for (const l of kata.match(BUNYI) || []) {
      const b = l.toLowerCase();
      if (/^(a|e|i|o|u|y[aeiou])$/.test(b)) out.push({ j: 'V', b, l });
      else if (b in SERAPAN) for (const x of SERAPAN[b]) out.push({ j: 'K', b: x, l: x === SERAPAN[b][0] ? l : '', serap: b });
      else if (b === 'y') out.push({ j: 'V', b: 'i', l });
      else out.push({ j: 'K', b, l });
    }
    return out;
  }

  // Satu kata → daftar blok [{L, V, T, l (Latin), k (keterangan)}]
  function blokKata(kata) {
    const u = bunyiKata(kata), bl = [];
    const akhirBebas = () => bl.length && bl[bl.length - 1].T == null && bl[bl.length - 1].V !== 18;
    for (let i = 0; i < u.length; i++) {
      const x = u[i], lanjut = u[i + 1], vokalLanjut = lanjut && lanjut.j === 'V';
      if (x.j === 'V') { bl.push({ L: 11, V: VOKAL[x.b], T: null, l: x.l, k: `vokal ${x.b} dengan ㅇ di depan` }); continue; }
      const b = x.b;
      if (b === "'") {
        if (vokalLanjut) { bl.push({ L: 11, V: VOKAL[lanjut.b], T: null, l: x.l + lanjut.l, k: `hamzah dengan ㅇ, vokal ${lanjut.b}` }); i++; }
        continue;
      }
      if (vokalLanjut) {
        if (b === 'l') {
          if (bl.length && bl[bl.length - 1].T === 'l') { /* ll: ㄹ akhir sudah ada */ }
          else if (akhirBebas()) { const p = bl[bl.length - 1]; p.T = 'l'; p.k += ', ㄹ akhir (l ditulis ganda)'; }
          else bl.push({ L: 11, V: 18, T: 'l', l: '', k: 'l di awal kata ditulis 을 + ㄹ' });
          bl.push({ L: 5, V: VOKAL[lanjut.b], T: null, l: x.l + lanjut.l, k: `l (ㄹ ganda) + vokal ${lanjut.b}` });
        } else if (b === 'ng') {
          if (akhirBebas()) { const p = bl[bl.length - 1]; p.T = 'ng'; p.l += x.l; p.k += ', ng sebagai ㅇ akhir'; }
          else bl.push({ L: 11, V: 18, T: 'ng', l: x.l, k: 'ng di awal kata ditulis 응' });
          bl.push({ L: 11, V: VOKAL[lanjut.b], T: null, l: lanjut.l, k: `vokal ${lanjut.b} dengan ㅇ di depan` });
        } else {
          bl.push({ L: AWAL[b], V: VOKAL[lanjut.b], T: null, l: x.l + lanjut.l, k: `${b} (${NAMA_JAMO[b]}) + vokal ${lanjut.b}` + (x.serap ? ` (${x.serap} ditulis ${SERAPAN[x.serap]})` : '') });
        }
        i++; continue;
      }
      // Konsonan tanpa vokal sesudahnya
      if (b in AKHIR) {
        if (akhirBebas()) { const p = bl[bl.length - 1]; p.T = b; p.l += x.l; p.k += `, ${b} sebagai huruf akhir`; }
        else bl.push({ L: 11, V: 18, T: b, l: x.l, k: `${b} di awal ditulis dengan 으` });
      } else {
        bl.push({ L: AWAL[b], V: 18, T: null, l: x.l, k: `${b} (${NAMA_JAMO[b]}) tanpa vokal, ditulis dengan ㅡ` });
      }
    }
    return bl;
  }

  // Memecah teks menjadi blok suku kata: [{a: Hangeul, l: Latin, k: keterangan}]
  function analisis(teks, { spasi = true } = {}) {
    const seg = [];
    for (const p of siapkan(teks).split(/([A-Za-z'^]+)/)) {
      if (!p) continue;
      if (/^[A-Za-z'^]+$/.test(p) && /[A-Za-z]/.test(p)) {
        for (const kata of p.split('^')) for (const b of blokKata(kata)) seg.push({ a: blokKe(b.L, b.V, b.T), l: b.l, k: b.k });
      } else for (const c of p) {
        if (!spasi && /[ \t\u00a0]/.test(c)) continue;
        seg.push({ a: c, l: c, k: '' });
      }
    }
    return seg;
  }

  function alihAksara(teks, opsi) {
    return analisis(teks, opsi).map(s => s.a).join('');
  }

  // Hangeul → Latin
  const AWAL_BALIK = ['g', 'k', 'n', 'd', 't', 'r', 'm', 'b', 'p', 's', 'ss', '', 'j', 'c', 'ch', 'gh', 'dh', 'bh', 'h'];
  const VOKAL_BALIK = ['a', 'ae', 'ya', 'yae', 'eo', 'e', 'yeo', 'ye', 'o', 'wa', 'wae', 'oe', 'yo', 'u', 'wo', 'we', 'wi', 'yu', '', 'ui', 'i'];
  const AKHIR_BALIK = { 0: '', 1: 'k', 4: 'n', 7: 't', 8: 'l', 16: 'm', 17: 'p', 19: 's', 21: 'ng' };
  function urai(teks) {
    // → [{L, V, T} atau {c: karakter lain}]
    const c = [...String(teks).normalize('NFC')], out = [];
    for (let i = 0; i < c.length; i++) {
      const k = c[i].codePointAt(0);
      if (k >= 0xAC00 && k <= 0xD7A3) { const s = k - 0xAC00; out.push({ L: Math.floor(s / 588), V: Math.floor(s % 588 / 28), T: s % 28 }); }
      else if (k >= 0x1100 && k <= 0x1112 || k === 0x112B) {
        const v = (c[i + 1] || '').codePointAt(0);
        if (v >= 0x1161 && v <= 0x1175) {
          const t = (c[i + 2] || '').codePointAt(0), punyaT = t >= 0x11A8 && t <= 0x11C2;
          out.push({ L: k === 0x112B ? 'w' : k - 0x1100, V: v - 0x1161, T: punyaT ? t - 0x11A7 : 0 }); i += punyaT ? 2 : 1;
        } else out.push({ c: c[i] });
      } else out.push({ c: c[i] });
    }
    return out;
  }
  function balik(teks) {
    const b = urai(teks);
    let out = '';
    for (let i = 0; i < b.length; i++) {
      const x = b[i];
      if (x.c !== undefined) { out += x.c; continue; }
      const n = b[i + 1] && b[i + 1].c === undefined ? b[i + 1] : null;
      let awal = x.L === 'w' ? 'w' : AWAL_BALIK[x.L];
      // ㄹ awal sesudah ㄹ akhir: l ganda, sudah ditulis oleh huruf akhir
      const p = b[i - 1] && b[i - 1].c === undefined ? b[i - 1] : null;
      if (x.L === 5 && p && p.T === 8) awal = '';
      out += awal + VOKAL_BALIK[x.V];
      if (x.T === 21 && n && n.L === 11) out += 'ng';
      else out += AKHIR_BALIK[x.T] ?? '';
    }
    return out.replace(/(^|[.!?]\s*|\n\s*)(\p{Ll})/gu, (m, a, c) => a + c.toUpperCase());
  }

  const TENTANG = Object.freeze({
    nama: 'Alih aksara Cia-Cia',
    pembuat: 'Mahesa Muhammad Elba',
    situs: 'https://aksara.terus.in/cia-cia',
    hakCipta: '© 2026 Mahesa Muhammad Elba'
  });

  root.AksaraCiaCia = { alihAksara, analisis, balik, siapkan, latinRapi, blokKe, AWAL, VOKAL, AKHIR, SERAPAN, NAMA_JAMO, TENTANG };
  if (typeof module !== 'undefined') module.exports = root.AksaraCiaCia;
})(typeof window !== 'undefined' ? window : globalThis);
