"""Lịch khám Tâm Anh, tra cứu bằng hai lần tìm kiếm nhị phân."""


def make_visits():
    """Có sẵn. Dữ liệu mẫu đã xếp theo (mã bác sĩ, giờ)."""
    return [("BS101", "08:00", "BN2001"), ("BS101", "09:30", "BN2005"), ("BS104", "08:30", "BN2002"),
            ("BS104", "10:00", "BN2006"), ("BS104", "14:00", "BN2009"), ("BS108", "07:30", "BN2003"),
            ("BS112", "08:00", "BN2004"), ("BS112", "13:30", "BN2008")]


def check_time(text):
    """Có sẵn. Kiểm tra giờ khám từ 07:00 đến 17:00."""
    t = text.strip()
    if not (len(t) == 5 and t[2] == ":" and t[:2].isdigit() and t[3:].isdigit()) or int(t[3:]) > 59 \
            or not "07:00" <= t <= "17:00":
        raise ValueError("Giờ khám phải có dạng HH:MM từ 07:00 đến 17:00")
    return t


def check_doctor(code):
    """Chuẩn hóa và kiểm tra mã bác sĩ."""
    value = code.strip().upper()
    if len(value) != 5 or value[:2] != "BS" or not (value[2:].isascii() and value[2:].isdigit()):
        raise ValueError("Mã bác sĩ phải có dạng BS và 3 chữ số")
    return value


def check_patient(code):
    """Chuẩn hóa và kiểm tra mã bệnh nhân."""
    value = code.strip().upper()
    if len(value) != 6 or value[:2] != "BN" or not value[2:].isdigit():
        raise ValueError("Mã bệnh nhân phải có dạng BN và 4 chữ số")
    return value


def first_position(visits, doctor):
    """Tìm vị trí đầu tiên có mã bác sĩ >= doctor."""
    lo, hi = 0, len(visits)
    while lo < hi:
        mid = (lo + hi) // 2
        if visits[mid][0] >= doctor:
            hi = mid
        else:
            lo = mid + 1
    return lo


def after_last(visits, doctor):
    """Tìm vị trí đầu tiên có mã bác sĩ > doctor."""
    lo, hi = 0, len(visits)
    while lo < hi:
        mid = (lo + hi) // 2
        if visits[mid][0] > doctor:
            hi = mid
        else:
            lo = mid + 1
    return lo


def visits_of(visits, doctor):
    """Trả vị trí đầu và một list mới chứa các lượt của bác sĩ."""
    start = first_position(visits, doctor)
    end = after_last(visits, doctor)
    return start, visits[start:end]


def add_visit(visits, doctor, time_text, patient):
    """Thêm lượt khám theo thứ tự (mã bác sĩ, giờ), không cho trùng giờ."""
    doctor = check_doctor(doctor)
    time_text = check_time(time_text)
    patient = check_patient(patient)

    start = first_position(visits, doctor)
    end = after_last(visits, doctor)

    # Tìm vị trí đầu tiên có giờ >= giờ cần thêm trong nhóm bác sĩ.
    lo, hi = start, end
    while lo < hi:
        mid = (lo + hi) // 2
        if visits[mid][1] >= time_text:
            hi = mid
        else:
            lo = mid + 1

    if lo < end and visits[lo][1] == time_text:
        raise ValueError(f"Bác sĩ {doctor} đã có lịch lúc {time_text}")

    visits.insert(lo, (doctor, time_text, patient))
    return lo
