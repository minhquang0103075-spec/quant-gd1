# quant-gd1

Code cho Giai đoạn 1 của lộ trình quant (14/12/2026 → 29/1/2027): giải tích nhiều biến áp dụng vào danh mục đầu tư, dùng dữ liệu cổ phiếu Việt Nam.

## Cấu trúc

| Thư mục | Nội dung |
|---|---|
| `week01/` … `week07/` | Bài code hằng ngày theo tab Lịch GĐ1 |
| `leetcode/` | Lời giải LeetCode, mỗi bài một file có test |
| `projects/` | Project lớn (DeMiguel 1/N, Monte Carlo…) |
| `data/` | Dữ liệu tải về (không đưa lên GitHub) |

## Cài môi trường

```bash
conda env create -f environment.yml
conda activate quant
python check_env.py
```

## Chạy test LeetCode

```bash
pytest leetcode -q
```
