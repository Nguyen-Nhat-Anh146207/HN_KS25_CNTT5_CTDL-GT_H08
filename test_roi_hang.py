"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("DG-101")
    q.enqueue("DG-102")
    q.enqueue("DG-103")

    ket_qua = q.roi_hang("DG-103")
    q.enqueue("DG-104")

    assert ket_qua is True
    assert q.to_list() == ["DG-101", "DG-102", "DG-104"]
    assert q.size() == 3


def test_roi_don_giat_dau_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("DG-101")
    q.enqueue("DG-102")

    ket_qua = q.roi_hang("DG-101")

    assert ket_qua is True
    assert q.to_list() == ["DG-102"]
    assert q.size() == 1
    assert q.dequeue() == "DG-102"
    assert q.is_empty() is True
