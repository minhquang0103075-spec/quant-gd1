"""Luyện tập khuôn mẫu "biến cộng dồn" – 4 bài, từ dễ đến khó.

Cách làm:
- Mỗi bài: xóa dòng `raise NotImplementedError` và tự viết code.
- Chạy:  pytest week01 -q
- Làm bài nào đúng thì test của bài đó chuyển sang "passed".
- Nhớ câu thần chú: Mở sổ – Đi từng ngày – Cộng tiền – Ghi sổ – Nộp sổ.
"""


# ---------------------------------------------------------------------------
# BÀI 1 – Tổng tiền nạp
# Cho danh sách số tiền nạp mỗi ngày, trả về TỔNG số tiền (một con số, không phải danh sách).
# Ví dụ: [100, 200, 50] -> 350
# Gợi ý: giống bài 1480 nhưng KHÔNG cần cuốn sổ ghi từng ngày, chỉ nộp số dư cuối.
# ---------------------------------------------------------------------------
def tong_tien(nap: list[int]) -> int:
    tong_tien = 0
    for so_tien in nap:
        tong_ tien += so_tien
    return tong_tien


# ---------------------------------------------------------------------------
# BÀI 2 – Số dư khi có cả nạp và rút
# Số dương là nạp, số âm là rút. Số dư ban đầu là `von_ban_dau` (không phải 0).
# Trả về danh sách số dư cuối mỗi ngày.
# Ví dụ: von_ban_dau = 1000, giao_dich = [200, -500, 100] -> [1200, 700, 800]
# Gợi ý: chỉ khác bài 1480 ở chỗ "mở sổ" – số dư bắt đầu từ đâu?
# ---------------------------------------------------------------------------
def so_du_theo_ngay(von_ban_dau: int, giao_dich: list[int]) -> list[int]:
    so_du = von_ban_dau
    ket_qua = []
    for gd in giao_dich:
        so_du += gd
        ket_qua.append(so_du)
    return ket_qua


# ---------------------------------------------------------------------------
# BÀI 3 – Giá cao nhất từ trước tới nay (đỉnh)
# Cho giá cổ phiếu mỗi ngày, trả về danh sách: ngày i ghi giá CAO NHẤT từ ngày đầu đến ngày i.
# Ví dụ: [10, 12, 11, 15, 14] -> [10, 12, 12, 15, 15]
# Không dùng hàm max() có sẵn.
# Gợi ý: thay "tổng" bằng "đỉnh". Mỗi ngày: nếu giá hôm nay cao hơn đỉnh thì đỉnh = giá hôm nay.
#        Cần lệnh if:   if a > b:
#                           (việc cần làm, thụt thêm 4 dấu cách)
#        Đỉnh ban đầu nên là giá ngày đầu tiên: nums[0]
# (Sau này dùng để tính max drawdown – mức sụt giảm từ đỉnh.)
# ---------------------------------------------------------------------------
def dinh_theo_ngay(gia: list[int]) -> list[int]:
    dinh = gia[0]
    ket_qua = []
    for x in gia:
        if x > dinh:
            dinh = x
        ket_qua.append(dinh)
    return ket_qua

    


# ---------------------------------------------------------------------------
# BÀI 4 (khó hơn) – Đếm số ngày giá tăng
# Đếm số ngày mà giá hôm nay CAO HƠN giá hôm trước.
# Ví dụ: [10, 12, 11, 15, 14] -> 2   (12 > 10, và 15 > 11)
# Gợi ý: cần nhớ "giá hôm trước". Tạo biến gia_hom_truoc = gia[0], rồi duyệt từ ngày thứ 2:
#        for x in gia[1:]:        # gia[1:] = danh sách bỏ phần tử đầu tiên
#        Cuối mỗi vòng nhớ cập nhật gia_hom_truoc = x
# ---------------------------------------------------------------------------
def dem_ngay_tang(gia: list[int]) -> int:
    raise NotImplementedError


# ============================ TEST – không sửa phần dưới ============================
def test_bai1_tong_tien():
    assert tong_tien([100, 200, 50]) == 350
    assert tong_tien([5]) == 5
    assert tong_tien([]) == 0


def test_bai2_so_du():
    assert so_du_theo_ngay(1000, [200, -500, 100]) == [1200, 700, 800]
    assert so_du_theo_ngay(0, [1, 2, 3, 4]) == [1, 3, 6, 10]
    assert so_du_theo_ngay(50, []) == []


def test_bai3_dinh():
    assert dinh_theo_ngay([10, 12, 11, 15, 14]) == [10, 12, 12, 15, 15]
    assert dinh_theo_ngay([5, 4, 3]) == [5, 5, 5]
    assert dinh_theo_ngay([7]) == [7]


def test_bai4_dem_ngay_tang():
    assert dem_ngay_tang([10, 12, 11, 15, 14]) == 2
    assert dem_ngay_tang([1, 2, 3, 4]) == 3
    assert dem_ngay_tang([4, 3, 2]) == 0
