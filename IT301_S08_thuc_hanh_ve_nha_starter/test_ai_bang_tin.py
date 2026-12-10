"""Test do AI viết kèm ai_bang_tin.py. Chạy: python -m pytest -q test_ai_bang_tin.py"""
from ai_bang_tin import count_with_prefix, oldest, remove_all
from bang_tin import Node, NoticeBoard


def chain(ids):
    """Tạo bảng tin bằng cách nối node có sẵn (không cần post), gán head, tail, size."""
    board = NoticeBoard()
    for nid in reversed(ids):
        board.head = Node(nid, board.head)
        if board.tail is None:
            board.tail = board.head
    board.size = len(ids)
    return board


def test_remove_all_two_places():
    board = chain(["TB1", "KT2", "TB1", "TB3"])
    assert remove_all(board, "TB1") == 2
    assert board.to_text() == "KT2 -> TB3 -> None"
    assert board.size == 2


def test_remove_all_missing():
    board = chain(["TB1", "TB2"])
    assert remove_all(board, "TB9") == 0
    assert board.to_text() == "TB1 -> TB2 -> None"


def test_count_with_prefix():
    assert count_with_prefix(chain(["KT1", "TB2", "KT3"]), "KT") == 2
    assert count_with_prefix(chain([]), "KT") == 0


def test_oldest():
    assert oldest(chain(["TB3", "TB2", "TB1"])) == "TB1"


def test_em_remove_all_lien_nhau():
    """Hai phần tử khớp đứng liền nhau ở giữa bảng tin."""
    board = chain(["TB1", "TB2", "TB2", "TB3"])
    assert remove_all(board, "TB2") == 2
    assert board.to_text() == "TB1 -> TB3 -> None"
    assert board.size == 2
    assert board.tail.value == "TB3"
    assert board.tail.next is None


def test_em_remove_all_o_cuoi():
    """Phần tử khớp nằm ở cuối (và nhiều phần tử khớp liên tiếp ở cuối): phải cập nhật tail và không lỗi."""
    board = chain(["TB1", "TB2", "TB3"])
    assert remove_all(board, "TB3") == 1
    assert board.to_text() == "TB1 -> TB2 -> None"
    assert board.size == 2
    assert board.tail.value == "TB2"
    assert board.tail.next is None

    board2 = chain(["TB1", "TB2", "TB2"])
    assert remove_all(board2, "TB2") == 2
    assert board2.to_text() == "TB1 -> None"
    assert board2.size == 1
    assert board2.head is board2.tail
    assert board2.tail.value == "TB1"
    assert board2.tail.next is None


def test_em_remove_all_rong_va_het():
    """Bảng tin rỗng và trường hợp mọi phần tử đều khớp."""
    empty = NoticeBoard()
    assert remove_all(empty, "TB1") == 0
    assert empty.head is None and empty.tail is None and empty.size == 0

    all_same = chain(["TB1", "TB1", "TB1"])
    assert remove_all(all_same, "TB1") == 3
    assert all_same.to_text() == "None"
    assert all_same.head is None and all_same.tail is None and all_same.size == 0


def test_em_count_with_prefix_bien():
    """Kiểm tra các trường hợp biên của count_with_prefix (đầu, cuối, liền nhau, tất cả khớp, không khớp)."""
    assert count_with_prefix(chain(["KT1", "TB2"]), "KT") == 1
    assert count_with_prefix(chain(["TB1", "KT2"]), "KT") == 1
    assert count_with_prefix(chain(["KT1", "KT2", "TB3"]), "KT") == 2
    assert count_with_prefix(chain(["KT1", "KT2", "KT3"]), "KT") == 3
    assert count_with_prefix(chain(["TB1", "TB2"]), "KT") == 0


def test_em_oldest_bang_rong():
    """Bảng tin rỗng phải trả None, không báo AttributeError; bảng 1 phần tử trả đúng mã đó."""
    assert oldest(NoticeBoard()) is None
    assert oldest(chain(["TB1"])) == "TB1"
