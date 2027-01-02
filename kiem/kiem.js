// Kiểm trước khi đẩy: câu, thẻ, ca bệnh, bài học và bộ sinh số nào thiếu căn cứ thì báo lỗi.
// Chạy: node kiem/kiem.js      (mã thoát 1 = còn lỗi, đừng đẩy)
const fs = require('fs'), path = require('path');
const s = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8').replace(/\r\n/g, '\n'), loi = [];
function lay(ten, dong) {
  const i = s.indexOf('\nvar ' + ten + '='), j = s.indexOf(dong, i);
  if (i < 0 || j < 0) throw Error('không thấy ' + ten);
  return (0, eval)('(' + s.slice(i + ten.length + 6, j + dong.length - 1) + ')');
}
const CC = JSON.parse(/\nvar CC=(.*);\n/.exec(s)[1]), FC = lay('FC', '\n];'), BB = lay('BB', '\n];'), LES = lay('LES', '\n];');
// WB, WT được nối thêm nhiều lần trong tệp: chạy cả đoạn từ «var WB=» tới lần nối cuối
const d0 = s.indexOf('\nvar WB='), d1 = s.indexOf('\n]', Math.max(s.lastIndexOf('WB=WB.concat('), s.lastIndexOf('WT=WT.concat(')));
const ND = require('vm').createContext({ get: (k, d) => d, put() {}, Q: lay('Q', '\n];') });
require('vm').runInContext(s.slice(d0, s.indexOf('\n', d1 + 1)), ND);
const { WB, WT } = ND;
const can = [];
WB.forEach((_, i) => can.push('b' + i)); WT.forEach((_, i) => can.push('t' + i)); FC.forEach((_, i) => can.push('f' + i)); BB.forEach((_, i) => can.push('k' + i));
LES.forEach((l, i) => { can.push('N' + (i + 1)); l.q.forEach((_, j) => can.push('L' + (i + 1) + '.' + j)); });
const G = Object.keys(lay('GEN', '\n};')).filter(k => k !== 'nut' && k !== 'bai').map(k => 'g.' + k), L = [...s.slice(s.indexOf('\nvar GLOG={'), s.indexOf('\n};', s.indexOf('\nvar GLOG={'))).matchAll(/\n(\w+):function/g)].map(m => 'g.log:' + m[1]);
can.push(...G, ...L, 'g.pi', 'g.mach0', 'g.mach1', 'g.mach2', 'g.mach3', 'g.mach4');
can.forEach(k => {
  const q = CC.Q[k];
  if (!q || !q.length) return loi.push(k + ': không có căn cứ');
  q.forEach(i => {
    const d = CC.D[i];
    if (!d || !String(d[2]).trim()) return loi.push(k + ': căn cứ rỗng');
    if ('qfh'.includes(d[0]) && !(d[1] >= 1 && fs.existsSync(path.join(__dirname, '..', 'trang', d[1] + '.webp')) && d[3] >= 0 && d[4] > d[3] && d[4] <= 1)) loi.push(k + ': sai trang hoặc vị trí');
  });
});
console.log([WB, WT, FC, BB, LES].map(x => x.length).join(' + ') + ' (tự luận, trắc nghiệm, thẻ, ca bệnh, bài học)');
console.log(can.length + ' mục cần căn cứ, ' + loi.length + ' lỗi');
loi.forEach(x => console.log('  ' + x));
process.exit(loi.length ? 1 : 0);
