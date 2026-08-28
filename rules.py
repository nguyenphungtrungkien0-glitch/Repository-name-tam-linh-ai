from dataclasses import dataclass
from typing import Dict, List

ELEMENTS = ["Kim", "Mộc", "Thủy", "Hỏa", "Thổ"]
ELEMENT_COLORS = {
    "Kim": ["Trắng", "Xám", "Ghi", "Vàng nhạt"],
    "Mộc": ["Xanh lá", "Xanh lục"],
    "Thủy": ["Đen", "Xanh dương", "Xanh navy"],
    "Hỏa": ["Đỏ", "Hồng", "Tím", "Cam"],
    "Thổ": ["Vàng", "Nâu", "Be"]
}
ELEMENT_NUMBERS = {
    "Kim": [6, 7],
    "Mộc": [3, 4],
    "Thủy": [1],
    "Hỏa": [9],
    "Thổ": [2, 5, 8]
}
GENERATING = {"Mộc": "Hỏa", "Hỏa": "Thổ", "Thổ": "Kim", "Kim": "Thủy", "Thủy": "Mộc"}
CONTROLLING = {"Mộc": "Thổ", "Thổ": "Thủy", "Thủy": "Hỏa", "Hỏa": "Kim", "Kim": "Mộc"}

# Đây là bộ quy tắc mặc định minh họa, có thể thay thế bằng bộ quy tắc/nguồn bạn muốn.
SCENARIOS = {
    "Công việc": {
        "good": ["Tập trung xử lý việc quan trọng", "Đàm phán rõ ràng", "Hoàn thiện hồ sơ"],
        "avoid": ["Quyết định khi đang nóng vội", "Ôm quá nhiều việc cùng lúc"],
    },
    "Ký hợp đồng": {
        "good": ["Kiểm tra điều khoản", "Xác nhận mốc thời gian và trách nhiệm", "Giữ giao tiếp điềm tĩnh"],
        "avoid": ["Ký khi chưa đọc kỹ điều khoản", "Thay đổi điều kiện vào phút cuối"],
    },
    "Tài chính": {
        "good": ["Rà soát dòng tiền", "Ưu tiên quyết định có dữ liệu", "Đặt giới hạn ngân sách"],
        "avoid": ["Đầu tư chỉ vì cảm xúc", "Dồn toàn bộ nguồn lực vào một quyết định"],
    },
    "Tình cảm": {
        "good": ["Nói chuyện thẳng thắn", "Dành thời gian lắng nghe"],
        "avoid": ["Suy diễn khi thiếu thông tin", "Tranh luận lúc cảm xúc cao"],
    },
    "Mua xe": {
        "good": ["Kiểm tra pháp lý và bảo hành", "Đối chiếu chi phí sở hữu"],
        "avoid": ["Mua vội chỉ vì khuyến mãi", "Bỏ qua kiểm tra kỹ thuật"],
    },
    "Nhà cửa": {
        "good": ["Kiểm tra hướng và công năng", "Lập danh sách việc theo giai đoạn"],
        "avoid": ["Ra quyết định lớn chỉ dựa trên một tiêu chí"],
    },
    "Tổng quan": {
        "good": ["Lập kế hoạch rõ ràng", "Ưu tiên một việc quan trọng nhất", "Giữ tinh thần cân bằng"],
        "avoid": ["Hấp tấp", "Ra quyết định thiếu dữ liệu"],
    }
}

CAN = ["Giáp", "Ất", "Bính", "Đinh", "Mậu", "Kỷ", "Canh", "Tân", "Nhâm", "Quý"]
CHI = ["Tý", "Sửu", "Dần", "Mão", "Thìn", "Tỵ", "Ngọ", "Mùi", "Thân", "Dậu", "Tuất", "Hợi"]
