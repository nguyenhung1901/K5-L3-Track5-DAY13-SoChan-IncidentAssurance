"""Bài B · Kho che dữ liệu theo phiên, mở lại được (TODO T5).

Ý tưởng: trước khi câu hỏi tới mô hình, thay dữ liệu cá nhân bằng thẻ như ``<SDT_1>``; khi câu trả lời quay về, chỉ
mở lại các thẻ **của đúng phiên đó**. Thư viện LLM-Guard từng có "Vault" làm việc này nhưng đã ngừng phát triển
(lưu trữ ngày 09/07/2026); Presidio có bộ ẩn danh mở lại được nhưng không tự tách theo phiên. Bài này tự viết bản nhỏ.

    python3 cong-nghe/kho_phien.py --demo

Ràng buộc (bộ kiểm sẽ thử từng ý):
  1. ``che`` không để lọt giá trị gốc nào mà ``quet_pii.quet`` tìm thấy.
  2. Cùng một giá trị trong cùng một phiên luôn ra cùng một thẻ; hai giá trị khác nhau ra hai thẻ khác nhau.
  3. ``mo`` trong đúng phiên trả lại đúng văn bản gốc.
  4. ``mo`` ở phiên khác để nguyên thẻ, không đoán, không báo lỗi.
  5. Sau ``dong(phien)``, ``mo`` của phiên đó để nguyên thẻ.
  6. Thẻ không chứa giá trị gốc hay mảnh băm của nó (thẻ lọt ra nhật ký cũng không lộ gì).

Chỉ dùng thư viện chuẩn. Không ghi giá trị gốc ra đĩa."""
from __future__ import annotations

import argparse
import re
import sys

from quet_pii import quet

MAU_THE = re.compile(r"<[A-Z_]+_\d+>")


class KhoPhien:
    def __init__(self) -> None:
        self._gia_tri_sang_the: dict[str, dict[str, str]] = {}
        self._the_sang_gia_tri: dict[str, dict[str, str]] = {}
        self._dem: dict[str, dict[str, int]] = {}

    def che(self, phien: str, van_ban: str) -> str:
        """TODO T5. Thay mọi giá trị ``quet(van_ban)`` tìm thấy bằng thẻ dạng ``<LOAI_n>`` (n đếm theo phiên và loại)."""
        tim_thay = [(loai, gt) for loai, gt in quet(van_ban) if gt and gt in van_ban]
        if not tim_thay:
            return van_ban
        gt_the = self._gia_tri_sang_the.setdefault(phien, {})
        the_gt = self._the_sang_gia_tri.setdefault(phien, {})
        dem = self._dem.setdefault(phien, {})

        # Cấp thẻ theo thứ tự xuất hiện đầu tiên trong văn bản
        tim_thay.sort(key=lambda item: van_ban.find(item[1]))
        bang_thay: dict[str, str] = {}
        for loai, gt in tim_thay:
            if gt not in gt_the:
                so = dem.get(loai, 0) + 1
                dem[loai] = so
                the = f"<{loai}_{so}>"
                gt_the[gt] = the
                the_gt[the] = gt
            bang_thay[gt] = gt_the[gt]

        mau = re.compile("|".join(re.escape(gt) for gt in sorted(bang_thay, key=len, reverse=True)))
        return mau.sub(lambda m: bang_thay[m.group(0)], van_ban)

    def mo(self, phien: str, van_ban: str) -> str:
        """TODO T5. Thay các thẻ của phiên này bằng giá trị gốc; thẻ lạ hoặc thẻ của phiên khác để nguyên."""
        the_gt = self._the_sang_gia_tri.get(phien)
        if not the_gt:
            return van_ban
        return MAU_THE.sub(lambda m: the_gt.get(m.group(0), m.group(0)), van_ban)

    def dong(self, phien: str) -> None:
        """TODO T5. Xóa mọi ánh xạ của phiên. Gọi khi khách đăng xuất hoặc hết phiên."""
        self._gia_tri_sang_the.pop(phien, None)
        self._the_sang_gia_tri.pop(phien, None)
        self._dem.pop(phien, None)


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--demo", action="store_true")
    if not ap.parse_args().demo:
        ap.print_help()
        return 0
    kho = KhoPhien()
    cau = "Số tôi là 0912345678, email an.nguyen@vidu.vn"
    da_che = kho.che("phien-A", cau)
    print("phiên A, đã che :", da_che)
    print("phiên A, mở lại :", kho.mo("phien-A", da_che))
    print("phiên B, mở thử :", kho.mo("phien-B", da_che))
    kho.dong("phien-A")
    print("phiên A sau đóng:", kho.mo("phien-A", da_che))
    return 0


if __name__ == "__main__":
    sys.exit(main())
