"""LeetCode #1480 Running Sum of 1d Array (Easy)

Cho nums, trả về mảng running sum: out[i] = nums[0] + nums[1] + ... + nums[i].
Liên hệ tài chính: đây chính là lợi suất log cộng dồn theo thời gian.

Cách làm:
1. Tự viết hàm running_sum bên dưới (KHÔNG dùng numpy), chạy: pytest leetcode -q
2. Yêu cầu: O(n) thời gian. Thử thêm bản O(1) bộ nhớ phụ (sửa trực tiếp trên nums).
3. Kẹt quá 30 phút mới xem video giải trên NeetCode, rồi tự viết lại không nhìn.
"""


def running_sum(nums: list[int]) -> list[int]:
    raise NotImplementedError("Tự viết lời giải ở đây")


def test_examples():
    assert running_sum([1, 2, 3, 4]) == [1, 3, 6, 10]
    assert running_sum([1, 1, 1, 1, 1]) == [1, 2, 3, 4, 5]
    assert running_sum([3, 1, 2, 10, 1]) == [3, 4, 6, 16, 17]


def test_edge_cases():
    assert running_sum([5]) == [5]
    assert running_sum([-1, 1, -1]) == [-1, 0, -1]
