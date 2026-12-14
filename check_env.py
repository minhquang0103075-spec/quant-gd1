"""Kiểm tra môi trường: chạy `python check_env.py`. Mọi dòng phải ra OK."""
import importlib
import sys

PACKAGES = ["numpy", "pandas", "scipy", "matplotlib", "statsmodels", "sympy", "sklearn", "pytest"]

print(f"Python {sys.version.split()[0]}")
ok = True
for name in PACKAGES:
    try:
        mod = importlib.import_module(name)
        print(f"  OK   {name:<12} {getattr(mod, '__version__', '')}")
    except ImportError:
        ok = False
        print(f"  THIẾU {name}")

try:
    import vnstock  # noqa: F401
    print("  OK   vnstock")
except Exception as e:  # vnstock đôi khi lỗi khi import vì cần mạng
    print(f"  CẢNH BÁO vnstock: {e}")

import numpy as np

# Kiểm tra nhanh: lợi suất cộng dồn (cũng là ý tưởng của LeetCode #1480)
r = np.array([0.01, -0.02, 0.015])
assert np.allclose(np.cumsum(r), [0.01, -0.01, 0.005])
print("Môi trường sẵn sàng." if ok else "Còn thiếu gói, cài lại bằng environment.yml.")
