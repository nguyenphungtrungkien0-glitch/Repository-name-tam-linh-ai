from datetime import date, datetime, timedelta
from typing import Dict, List, Tuple
from rules import ELEMENTS, ELEMENT_COLORS, ELEMENT_NUMBERS, GENERATING, CONTROLLING, CAN, CHI, SCENARIOS


def reduce_number(n: int, keep_master: bool = True) -> int:
    while n > 9 and not (keep_master and n in (11, 22, 33)):
        n = sum(int(x) for x in str(n))
    return n


def life_path(d: date) -> int:
    # Hệ Pythagoras đơn giản: tổng toàn bộ chữ số ngày sinh.
    return reduce_number(sum(int(x) for x in d.strftime('%d%m%Y')))


def personal_year(dob: date, target: date) -> int:
    return reduce_number(dob.day + dob.month + target.year)


def personal_month(dob: date, target: date) -> int:
    return reduce_number(personal_year(dob, target) + target.month)


def personal_day(dob: date, target: date) -> int:
    return reduce_number(personal_month(dob, target) + target.day)


def zodiac_stem_branch(year: int) -> Tuple[str, str]:
    # Neo-0 = năm 4 TCN theo chu kỳ; dùng công thức thông dụng cho năm dương lịch.
    return CAN[(year + 6) % 10], CHI[(year + 8) % 12]


def year_element(year: int) -> str:
    # Ngũ hành nạp âm theo cặp Can-Chi, bảng 60 năm.
    nay_am = [
        'Kim','Kim','Hỏa','Hỏa','Mộc','Mộc','Thổ','Thổ','Kim','Kim',
        'Hỏa','Hỏa','Mộc','Mộc','Thổ','Thổ','Kim','Kim','Hỏa','Hỏa',
        'Mộc','Mộc','Thổ','Thổ','Kim','Kim','Hỏa','Hỏa','Mộc','Mộc',
        'Thổ','Thổ','Kim','Kim','Hỏa','Hỏa','Mộc','Mộc','Thổ','Thổ',
        'Kim','Kim','Hỏa','Hỏa','Mộc','Mộc','Thổ','Thổ','Kim','Kim',
        'Hỏa','Hỏa','Mộc','Mộc','Thổ','Thổ','Kim','Kim','Hỏa','Hỏa'
    ]
    idx = ((year - 4) % 60)
    return nay_am[idx]


def day_can_chi(d: date) -> Tuple[str, str]:
    # Mốc công thức thường dùng: 2000-01-07 = Giáp Tý. Đây là xấp xỉ lịch can chi ngày.
    anchor = date(2000, 1, 7)
    idx = (d - anchor).days % 60
    return CAN[idx % 10], CHI[idx % 12]


def base_score(dob: date, target: date, scenario: str) -> int:
    lp = life_path(dob)
    pd = personal_day(dob, target)
    py = personal_year(dob, target)
    score = 60
    score += (pd in (1, 3, 5, 6, 8)) * 8
    score += (py in (1, 6, 8, 9)) * 6
    score += (lp in (1, 3, 6, 8, 9)) * 4
    score += (target.weekday() < 5) * 3
    score += {"Ký hợp đồng": 2, "Công việc": 2, "Tài chính": 1}.get(scenario, 0)
    return min(98, int(score))


def preferred_element_numbers(element: str, personal_day_value: int) -> List[int]:
    own = ELEMENT_NUMBERS[element]
    generated = ELEMENT_NUMBERS[GENERATING[element]]
    # Chọn tối đa 5 số duy nhất.
    nums = own + generated + [personal_day_value]
    out = []
    for n in nums:
        if n not in out:
            out.append(n)
    return out[:5]


def recommend_colors(element: str, personal_day_value: int) -> Tuple[List[str], List[str]]:
    good = ELEMENT_COLORS[element][:3]
    generated = ELEMENT_COLORS[GENERATING[element]][:2]
    for c in generated:
        if c not in good:
            good.append(c)
    bad = ELEMENT_COLORS[CONTROLLING[element]][:3]
    if personal_day_value in (5, 8):
        # Tăng nhẹ ưu tiên nhóm Thổ trong bộ mặc định.
        for c in ELEMENT_COLORS['Thổ'][:1]:
            if c not in good:
                good.append(c)
    return good[:5], bad


def get_hours(target: date) -> Dict[str, str]:
    # Khung giờ tham khảo theo quy tắc demo, không phải lịch hoàng đạo chuẩn.
    good = ["07:00–09:00", "09:00–11:00", "15:00–17:00"]
    if target.weekday() >= 5:
        good = ["09:00–11:00", "13:00–15:00", "19:00–21:00"]
    return {"good": ", ".join(good), "avoid": "11:00–13:00 nếu cần quyết định quan trọng"}


def analyze(name: str, dob: date, gender: str, birth_time: str, target: date, scenario: str, birth_place: str = "") -> Dict:
    lp = life_path(dob)
    py = personal_year(dob, target)
    pm = personal_month(dob, target)
    pd = personal_day(dob, target)
    stem, branch = zodiac_stem_branch(dob.year)
    element = year_element(dob.year)
    day_stem, day_branch = day_can_chi(target)
    score = base_score(dob, target, scenario)
    colors_good, colors_bad = recommend_colors(element, pd)
    numbers = preferred_element_numbers(element, pd)
    hours = get_hours(target)
    scenario_rules = SCENARIOS.get(scenario, SCENARIOS['Tổng quan'])

    strengths = {
        1: 'Khởi xướng, độc lập', 2: 'Hợp tác, tinh tế', 3: 'Sáng tạo, giao tiếp',
        4: 'Kỷ luật, xây nền', 5: 'Linh hoạt, trải nghiệm', 6: 'Trách nhiệm, cân bằng',
        7: 'Chiêm nghiệm, học hỏi', 8: 'Quản trị, mục tiêu vật chất', 9: 'Hoàn thiện, đóng góp',
        11: 'Trực giác và cảm nhận', 22: 'Tầm nhìn và xây dựng lớn', 33: 'Phụng sự và truyền cảm hứng'
    }
    return {
        'name': name or 'Chưa nhập tên', 'gender': gender, 'birth_time': birth_time, 'birth_place': birth_place,
        'dob': dob.strftime('%d/%m/%Y'), 'target': target.strftime('%d/%m/%Y'), 'scenario': scenario,
        'life_path': lp, 'life_path_meaning': strengths[lp], 'personal_year': py, 'personal_month': pm, 'personal_day': pd,
        'can': stem, 'chi': branch, 'element': element, 'day_can': day_stem, 'day_chi': day_branch,
        'score': score, 'good_colors': colors_good, 'bad_colors': colors_bad, 'numbers': numbers,
        'good_hours': hours['good'], 'avoid_hours': hours['avoid'], 'do': scenario_rules['good'], 'avoid': scenario_rules['avoid'],
        'disclaimer': 'Kết quả là tham khảo theo bộ quy tắc mặc định của ứng dụng; không phải dự đoán khoa học hoặc bảo đảm kết quả thực tế.'
    }
