from datetime import date


# Kiểm tra và đổi dữ liệu nhập sang số nguyên
def to_int(data, key, min_value=0, default=None):
    value = data.get(key, default)
    try:
        value = int(value)
    except (TypeError, ValueError):
        raise ValueError(f"{key}: bỏ trống hoặc sai định dạng")
    if value < min_value:
        raise ValueError(f"{key}: phải từ {min_value} trở lên")
    return value


# Kiểm tra và đổi chuỗi sang ngày
def to_date(data, key):
    try:
        return date.fromisoformat(data.get(key))
    except (TypeError, ValueError):
        raise ValueError(f"{key}: ngày không hợp lệ (dd/mm/yyyy)")


# Đổi đối tượng thành dict để trả JSON
def to_dict(obj):
    result = {}
    for c in obj.__mapper__.columns:
        if c.key != "password":
            v = getattr(obj, c.key)
            result[c.key] = v.name if hasattr(v, "name") and hasattr(v, "value") else \
                v.isoformat() if hasattr(v, "isoformat") else v
    return result
