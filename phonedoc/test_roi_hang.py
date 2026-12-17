"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục phonedoc: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_may_cuoi_hang():
    queue = LinkedQueue()
    queue.enqueue(1)
    queue.enqueue(2)
    queue.enqueue(3)
    assert queue.roi_hang(3) is True
    assert queue.to_list() == [1, 2]
    assert queue.size() == 2
    assert queue.tail.value == 2
    assert queue.tail.next is None
    


def test_roi_may_dau_hang():
    queue = LinkedQueue()
    queue.enqueue(1)
    queue.enqueue(2)
    queue.enqueue(3)
    assert queue.roi_hang(1) is True
    assert queue.to_list() == [2, 3]
    assert queue.size() == 2
    assert queue.head.value == 2
