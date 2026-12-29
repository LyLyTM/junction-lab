# junction-lab

Mô hình đồ chơi chính xác (exact toy models) quanh các số headline của
JunctionAgent — tác tử CAD rà soát mô hình theo từng junction (chỗ gân
gặp vách) trên chi tiết thành mỏng quét một phần.

**English summary:** Exact, standard-library-only toy models around the
headline numbers of arXiv:2612.40423 (JunctionAgent: 615 → 217 junction
errors on 112 test parts, clean-model share 75% → 86%, existing methods
about 1%). Rounding inversion, error-concentration bounds, paired-test
bounds from marginals alone, zero-inflated-Poisson clustering and
coverage/fix-rate algebra; no reproduction of the paper's agent,
benchmark, scans or measurements.

## Nguồn số liệu

Chỉ đọc abstract của arXiv:2612.40423, "Where Ribs Meet Walls: Junction
Evidence for CAD Agents on Partially Scanned Thin-Walled Parts"
(Shaocong Dong, Xiangjun Gao, Lihe Ding, Ping Yin, Dan Xu, nộp
24/12/2026): trong các thử nghiệm ghép cặp cố định trước, JunctionAgent
mắc ít hơn 65% lỗi junction so với một tác tử code frontier trên 112 chi
tiết kiểm tra (615 xuống 217) và nâng tỉ lệ mô hình không có lỗi
junction nào từ 75% lên 86%, thời gian chạy tương đương; các phương
pháp tái dựng hiện có đạt khoảng 1%. Mọi thứ ngoài các số headline trên
là hình thức hoá tự dựng; giả định mẫu số 112 cho tỉ lệ sạch được ghi rõ
ở từng chỗ dùng.

## Phát hiện chính (kiểm chứng bằng test + benchmark)

- **65% là làm tròn của 64,72%.** Giảm đúng 398/615 lỗi, còn lại
  217/615 ≈ 35,28%; lỗi mỗi chi tiết 5,491 → 1,9375, tiết kiệm 3,554
  lỗi/chi tiết. Nếu thời gian chạy bằng nhau thật, tác tử có thể chạy
  lâu gấp 615/217 ≈ 2,83 lần mà vẫn ngang lỗi-trên-thời-gian của đối
  chứng.
- **Tỉ lệ sạch khoá đúng một bộ đếm duy nhất (nếu mẫu số 112).** 75%
  của 112 chỉ có thể là 84 mô hình, 86% chỉ có thể là 96, và ~1% của
  phương pháp cũ chỉ có thể là 1. Vậy mức tăng thật là 12 mô hình =
  3/28 ≈ 10,71 điểm phần trăm, không phải 11. Census mẫu số: n=50
  không thể cho 75% làm tròn; n=224 cho {167,168,169} và {192,193}.
- **Giảm lỗi tách thành hai nửa gần bằng nhau.** Mô hình còn lỗi giảm
  28 → 16 (−42,86%), và lỗi trên mỗi mô hình còn lỗi giảm 21,96 →
  13,56 (−38,25%); tích hai hệ số đúng bằng 217/615. Theo thang log,
  53,7% mức giảm đến từ ít mô hình bẩn hơn, 46,3% từ mô hình bẩn nhẹ
  hơn — headline tổng không phân biệt được hai cơ chế này.
- **Lỗi cụm cực mạnh, không hề Poisson.** Trung bình 5,491 lỗi/chi
  tiết mà 75% mô hình sạch: Poisson thuần dự đoán chỉ 0,41% sạch.
  Mô hình zero-inflated Poisson khớp cả hai số với μ ≈ 21,96 lỗi trên
  nhóm không-miễn-nhiễm — đúng bằng lỗi/mô hình bẩn. Phía tác tử:
  Poisson dự đoán 14,41% sạch so với 85,71% quan sát. Hệ quả: trung
  bình lỗi/chi tiết gần như không nói gì về mô hình điển hình (trung
  vị là 0 ở cả hai phía).
- **Biên tập trung rất rộng.** Chỉ từ tổng và số mô hình bẩn, mô hình
  tệ nhất phía đối chứng mang từ 22 tới 588 lỗi (3,58%–95,61% tổng);
  phía tác tử từ 14 tới 202. Abstract không cho biết phân phối, nên
  "giảm 65%" tương thích cả với sửa đều khắp lẫn sửa một vài mô hình
  thảm hoạ.
- **Marginal ghép cặp không tự bảo đảm ý nghĩa thống kê.** Tăng ròng
  12 mô hình sạch, nhưng số mô hình thụt lùi (sạch → bẩn) có thể từ 0
  tới 16; χ² McNemar tương thích trải 3,27–12,00. Chỉ khi thụt lùi
  ≤ 12 mới còn p < 0,05 — từ 13 mô hình thụt lùi trở đi, cùng hai con
  số headline 75%/86% không còn đạt ngưỡng. Cần bảng ghép cặp thật.
- **Tỉ lệ junction "scan không quyết được" bị chặn trên.** Đồ chơi:
  verdict phủ (1−u) junction, tỉ lệ sửa đúng f trong phần phủ, không
  sinh lỗi mới thì (1−u)·f = 64,72%. u = 10/20/30% đòi f =
  71,91/80,89/92,45%; và u tối đa 35,28% ngay cả khi sửa hoàn hảo.
  Nếu u thật lớn hơn thế, headline buộc phải có cơ chế khác (sửa cả
  chỗ không verdict, hoặc lỗi mới âm — không thể).
- **Mỗi chi tiết trung bình ít nhất 6 junction.** Nếu mỗi junction tối
  đa một lỗi, 615 lỗi/112 chi tiết buộc trung bình ≥ 6 junction/chi
  tiết (J=5 cho tỉ lệ lỗi 109,8% — không thể). Census tỉ lệ lỗi mỗi
  junction: J=10/20/50 cho đối chứng 54,91/27,46/10,98%, tác tử
  19,38/9,69/3,88%.
- **So với ~1% của phương pháp cũ, odds ratio là 297 và 608.** Nhưng
  Wilson 95% của 84/112 là [66,24%; 82,10%] và của 96/112 là
  [78,05%; 91,01%] — chồng nhau; SE không ghép cặp của hiệu là 5,24
  điểm phần trăm. CI Poisson độc lập cho tỉ lệ lỗi còn lại
  [0,302; 0,412] (giảm 58,81–69,77%), và cụm lỗi thật làm khoảng
  thật rộng hơn nữa.
- **Đích sạch tiếp theo rất dốc.** Từ 96/112, đạt ≥90/95/99% sạch cần
  mô hình bẩn còn ≤ 11/5/1 — tức phải xoá sạch lỗi ở thêm 5/11/15 mô
  hình, trong khi 217 lỗi còn lại nằm ở đúng 16 mô hình đó.

## Chạy

```bash
python3 tests/test_junction.py   # 22 tests
python3 benchmarks/bench.py      # census tables
```

Thư viện chuẩn thuần, số học `Fraction` chính xác ở mọi đại lượng hữu
tỉ. Giấy phép MIT.
