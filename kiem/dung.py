#!/usr/bin/env python3
"""Dựng bảng căn cứ của mọi câu hỏi từ can_cu.txt rồi ghi vào index.html.

  python kiem/dung.py bao_cao.pdf          soát và ghi vào index.html
  python kiem/dung.py bao_cao.pdf --soat   chỉ soát

Trang dẫn không gõ tay cho câu hỏi: mỗi câu trỏ tới một đoạn trích, một công thức
hoặc một hình có thật trong báo cáo, máy tìm đoạn đó trên trang rồi lấy số trang và
vị trí. Không tìm thấy là dừng. Nội dung báo cáo không có thì ghi chú bắt đầu bằng
«!» (ngoài báo cáo) hoặc «?» (cách tính từ số trong báo cáo), kèm công thức.
Cần: pip install pypdfium2
"""
import json
import pathlib
import re
import sys

import pypdfium2

O = pathlib.Path(__file__).resolve().parent
LE = 20          # trang in 1 là trang thứ 21 của tệp PDF
CUOI = 129
CAT, CAO = 27, 777.3   # ảnh trang đã cắt lề: điểm PDF


def gon(s):
    return re.sub(r"\s+", " ", s.replace("\ufffe", "").replace("\xad", "")).strip()


def dinh(s):
    return re.sub(r"[\s\x00\ufffe\xad\u00a0\u202f]+", "", s)


class BaoCao:
    def __init__(self, tep):
        self.d = pypdfium2.PdfDocument(tep)
        self.chu, self.o = {}, {}
        for n in range(1, CUOI + 1):
            self.chu[n] = gon(self.d[n + LE].get_textpage().get_text_range())

    def trang(self, n):
        if n not in self.o:
            pg = self.d[n + LE]
            h, t, s, q = pg.get_size()[1], pg.get_textpage(), "", []
            for k in range(t.count_chars()):
                c = dinh(t.get_text_range(k, 1)[:1])
                if c:
                    _, b, _, tr = t.get_charbox(k)
                    s += c
                    q.append(((h - tr - CAT) / CAO, (h - b - CAT) / CAO))
            self.o[n] = s, q
        return self.o[n]

    def vi_tri(self, n, doan, cuoi=False):
        s, q = self.trang(n)
        d = dinh(doan)
        i = s.rfind(d) if cuoi else s.find(d)
        e = i + len(d)
        if i < 0:     # chỗ ngắt dòng hay công thức bị đổi ký tự: lấy theo đầu và đuôi đoạn
            i = next((x for x in (s.find(d[:m]) for m in (40, 25, 15)) if x >= 0), -1)
            j = s.find(d[-12:], max(i, 0))
            e = j + 12 if 0 <= j < i + len(d) + 40 else i + len(d)
        z = [a for a in q[i:e] if a[1] > a[0]] if i >= 0 else []
        if not z:
            return None
        return [round(max(0, min(a for a, _ in z) - .004), 3), round(min(1, max(b for _, b in z) + .004), 3)]


def doc(tep, bc):
    loi, kho, cau = [], {}, {}

    def doan(t, ten):
        m = re.match(r"(\d+)~(.*)$", t, re.S)
        if not m:
            loi.append(f"{ten}: sai cú pháp {t!r}")
            return None
        n, s, them = int(m[1]), m[2].strip(), 0
        p, x = bc.chu[n], re.search(r" \+(\d)$", m[2])
        if x:
            s, them = m[2][:x.start()].strip(), int(x[1])
        a, _, b = s.partition("..")
        a, b = gon(a), gon(b)
        i = p.find(a)
        if i < 0:
            loi.append(f"{ten}: trang {n} không có «{a}»")
            return None
        if b:
            j = p.find(b, i)
            if j < 0:
                loi.append(f"{ten}: trang {n} không có «{b}» sau «{a}»")
                return None
            e = j + len(b)
        else:
            e, het = i, re.compile(r"\.(?=\s+[❖–\-]?\s*[A-ZĐÁÀẢÂĂÊÔƠƯÚỞỐỔỒỌÝ$]|\s*$)")
            for _ in range(them + 1):
                y = het.search(p, max(e + 1, i + len(a) - 1))
                e = y.end() if y else len(p)
        t = re.sub(r"(?<!mục)( \d\.\d(\.\d)?\.| ❖[^.]*)$", "", p[i:e])
        v = bc.vi_tri(n, t)
        if not v:
            loi.append(f"{ten}: không định được vị trí trên trang {n}")
            return None
        return ["q", n, t] + v

    for l in tep.read_text(encoding="utf-8").split("\n"):
        if not l.strip() or l[0] == "#":
            continue
        if l[0] == "=":
            k, n, t = l[1:].split(" ", 2)
            n = int(n)
            moc = f"({k[1:]})" if k[0] == "F" else gon(t)
            v = bc.vi_tri(n, moc, k[0] == "F") if moc in bc.chu[n] else None
            if not v:
                loi.append(f"{k}: trang {n} không có «{moc}»")
            elif k[0] == "F":
                kho[k] = ["f", n, t, round(max(0, v[0] - .012), 3), round(v[1] + .012, 3), k[1:]]
            else:
                kho[k] = ["h", n, t] + v + [re.sub(r"(\d[a-h])\d$", r"\1", k[1:])]
        elif l[0] == "@":
            k, t = l[1:].split(" ", 1)
            kho[k] = doan(t, k)
        else:
            k, t = l.split(": ", 1)
            if k in cau:
                loi.append(f"{k}: ghi hai lần")
            cau[k] = []
            for z in t.split(" ; "):
                z = z.strip()
                if z[0] in "!?":
                    cau[k].append([z[0], 0, z[1:].strip()])
                elif re.match(r"\d+~", z):
                    cau[k].append(doan(z, k))
                elif z in kho:
                    cau[k].append(kho[z])
                else:
                    loi.append(f"{k}: không có tên «{z}»")
            if not cau[k]:
                loi.append(f"{k}: không có căn cứ")
    return cau, loi


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    cau, loi = doc(O / "can_cu.txt", BaoCao(sys.argv[1]))
    for x in loi:
        print("LỖI", x)
    if loi:
        sys.exit(f"{len(loi)} lỗi, không ghi gì")
    ds, so, q = [], {}, {}
    for k, v in cau.items():
        q[k] = []
        for e in v:
            j = json.dumps(e, ensure_ascii=False)
            if j not in so:
                so[j] = len(ds)
                ds.append(e)
            q[k].append(so[j])
    print(f"{len(cau)} mục, {len(ds)} căn cứ")
    if "--soat" in sys.argv:
        return
    t = O.parent / "index.html"
    s = t.read_bytes().decode("utf-8")
    moi = "var CC=" + json.dumps({"D": ds, "Q": q}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + ";"
    s, n = re.subn(r"(?m)^var CC=.*?;(?=\r?$)", lambda _: moi, s, count=1)
    if n != 1:
        sys.exit("index.html không có dòng «var CC=»")
    t.write_bytes(s.encode("utf-8"))
    print("đã ghi index.html")


if __name__ == "__main__":
    main()
