"""Bảng tin thông báo khóa học của Rikkei Learn (bài thực hành về nhà, Session 08).

Thông báo mới nhất đứng đầu (head), cũ nhất đứng cuối (tail).
Chạy thử: python bang_tin.py
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value          # mã thông báo, ví dụ "TB101"
        self.next = next


class NoticeBoard:
    """Danh sách liên kết đơn có head, tail và size (số thông báo đang hiện)."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def to_text(self):
        parts = []
        current = self.head
        while current is not None:
            parts.append(current.value)
            current = current.next
        return " -> ".join(parts + ["None"])


def post(board, notice_id):
    """Đăng thông báo mới lên đầu bảng tin trong O(1)."""
    new_node = Node(notice_id, board.head)
    board.head = new_node
    if board.tail is None:
        board.tail = new_node
    board.size += 1


def latest(board, k):
    """Trả list mã của tối đa k thông báo đầu bảng tin, theo thứ tự; không làm đổi bảng tin."""
    result = []
    current = board.head
    while current is not None and len(result) < k:
        result.append(current.value)
        current = current.next
    return result


def pin(board, notice_id):
    """Ghim: chuyển thông báo notice_id đầu tiên lên đầu bảng tin. Có thì trả True, không có thì trả False.

    Thông báo đã ở đầu thì giữ nguyên và trả True. Không tạo node mới.
    """
    if board.head is None:
        return False
    if board.head.value == notice_id:
        return True

    prev = board.head
    current = board.head.next
    while current is not None:
        if current.value == notice_id:
            # Gỡ chính node current ra khỏi vị trí cũ
            prev.next = current.next
            if current is board.tail:
                board.tail = prev
            # Gắn chính node current lên đầu bảng tin
            current.next = board.head
            board.head = current
            return True
        prev = current
        current = current.next
    return False


def archive_old(board, keep):
    """Giữ lại keep thông báo đầu bảng tin, cắt phần còn lại. Trả list mã đã cắt theo thứ tự trên bảng tin.

    keep = 0 thì cắt hết; keep lớn hơn hoặc bằng số thông báo thì không cắt gì, trả list rỗng.
    """
    if keep >= board.size:
        return []

    if keep <= 0:
        archived = []
        current = board.head
        while current is not None:
            archived.append(current.value)
            current = current.next
        board.head = None
        board.tail = None
        board.size = 0
        return archived

    # Duyệt đến node thứ keep (sẽ trở thành tail mới)
    new_tail = board.head
    for _ in range(keep - 1):
        new_tail = new_tail.next

    cut_node = new_tail.next
    new_tail.next = None
    board.tail = new_tail
    board.size = keep

    archived = []
    current = cut_node
    while current is not None:
        archived.append(current.value)
        current = current.next
    return archived


# Phần B: ghi Big-O thời gian dạng "O(1)", "O(n)", "O(n²)" (hoặc "O(n^2)"), n là số thông báo trên bảng tin.
ANSWERS = {
    "post": "O(1)",             # post của em
    "pin_xau_nhat": "O(n)",     # pin của em, trường hợp xấu nhất
    "archive_old": "O(n)",      # archive_old của em, trường hợp xấu nhất
    "list_post_dau": "O(n)",    # nếu lưu bảng tin bằng list Python, tin mới chèn vào đầu bằng insert(0, notice_id)
}


if __name__ == "__main__":
    board = NoticeBoard()
    for nid in ["TB101", "TB102", "TB103", "TB104", "TB105"]:
        post(board, nid)
    print(board.to_text(), "| size:", board.size)
    print("3 tin mới nhất:", latest(board, 3))
    print("ghim TB101:", pin(board, "TB101"), "|", board.to_text(), "| tail:", board.tail.value)
    print("lưu trữ:", archive_old(board, 2), "|", board.to_text(), "| size:", board.size)
