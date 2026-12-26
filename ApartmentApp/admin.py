# Trang quản trị cho chức năng bổ sung: khoản chi, thiết bị, sự cố
from flask import redirect
from flask_admin import Admin, BaseView, expose
from flask_admin.contrib.sqla import ModelView
from flask_admin.theme import Bootstrap4Theme
from flask_login import logout_user, current_user
from ApartmentApp import app, db, dao
from ApartmentApp.models import RoleEnum, ThietBi, SuCo, KhoanChi


# Lớp cha: chỉ quản lý được vào
class AuthenticatedView(ModelView):
    # Kiểm tra quyền truy cập
    def is_accessible(self) -> bool:
        return current_user.is_authenticated and current_user.role == RoleEnum.QUANLY


class ThietBiView(AuthenticatedView):
    column_list = ["id", "name", "vi_tri", "tinh_trang"]
    form_columns = ["name", "vi_tri", "tinh_trang"]
    column_labels = {"id": "Mã", "name": "Tên thiết bị", "vi_tri": "Vị trí", "tinh_trang": "Tình trạng"}
    column_formatters = {
        "tinh_trang": lambda v, c, m, p: {"HOAT_DONG": "Hoạt động", "HONG": "Hỏng",
                                          "DANG_SUA": "Đang sửa"}[m.tinh_trang.name]
    }


class SuCoView(AuthenticatedView):
    column_list = ["id", "name", "thiet_bi", "ngay", "da_xu_ly"]
    form_columns = ["name", "thiet_bi", "ngay", "da_xu_ly"]
    column_labels = {"id": "Mã", "name": "Mô tả sự cố", "thiet_bi": "Thiết bị",
                     "ngay": "Ngày", "da_xu_ly": "Đã xử lý"}


# Ghi nhận khoản chi
class KhoanChiView(AuthenticatedView):
    column_list = ["id", "name", "so_tien", "ngay_chi"]
    form_columns = ["name", "so_tien", "ngay_chi"]
    column_labels = {"id": "Mã", "name": "Nội dung chi", "so_tien": "Số tiền", "ngay_chi": "Ngày chi"}


# Nút về trang chủ
class MyHomeView(BaseView):
    @expose("/")
    def index(self):
        return redirect("/")


# Nút đăng xuất
class MyLogoutView(BaseView):
    # Trang hiển thị chính
    @expose("/")
    def index(self):
        logout_user()
        return redirect("/login")

    # Kiểm tra quyền truy cập
    def is_accessible(self) -> bool:
        return current_user.is_authenticated


admin = Admin(app, name="QUẢN LÝ CĂN HỘ MINI", theme=Bootstrap4Theme())
admin.add_view(KhoanChiView(KhoanChi, db.session, name="Khoản chi"))
admin.add_view(ThietBiView(ThietBi, db.session, name="Thiết bị an ninh"))
admin.add_view(SuCoView(SuCo, db.session, name="Sự cố"))
admin.add_view(MyHomeView("Trang chủ"))
admin.add_view(MyLogoutView("Đăng xuất"))
