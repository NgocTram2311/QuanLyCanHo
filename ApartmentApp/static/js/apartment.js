// Hàm gọi API dùng chung
function callApi(url, method, data, onSuccess) {
    fetch(url, {
        method: method,
        body: JSON.stringify(data),
        headers: {"Content-Type": "application/json"}
    }).then(res => res.json()).then(result => {
        if (result.err_msg)
            alert(result.err_msg);
        else
            onSuccess(result);
    }).catch(() => alert("Lỗi hệ thống!"));
}

// Lấy dữ liệu form thành object
function formData(form) {
    return Object.fromEntries(new FormData(form));
}

// Nút lập hợp đồng
function addHopDong(form) {
    callApi("/api/hop-dong", "post", formData(form), () => {
        alert("Lập hợp đồng thành công");
        location.reload();
    });
}

// Nút xác nhận thanh lý
function thanhLy(id, form) {
    if (confirm("Xác nhận thanh lý hợp đồng?")) {
        const data = formData(form);
        data.hoan_coc = form.hoan_coc.checked;
        callApi(`/api/hop-dong/${id}/thanh-ly`, "put", data, () => {
            alert("Thanh lý thành công");
            location.href = "/thanh-ly";
        });
    }
}

// Nút xem trước hóa đơn
function previewHoaDon(form) {
    callApi("/api/hoa-don/xem-truoc", "post", formData(form), r => {
        const box = document.getElementById("preview");
        box.innerText = `Phòng ${r.tien_phong} | Phí ${r.phi_dich_vu} | Tổng ${r.tong_tien.toLocaleString()} đ`;
        box.classList.remove("d-none");
        document.getElementById("btnSave").classList.remove("d-none");
    });
}

// Nút lưu hóa đơn
function addHoaDon(form) {
    callApi("/api/hoa-don", "post", formData(form), () => {
        alert("Lập hóa đơn thành công");
        location.reload();
    });
}

// Nút thu tiền
function thanhToan(id, form) {
    callApi(`/api/hoa-don/${id}/thanh-toan`, "post", formData(form), () => {
        alert("Thanh toán thành công");
        location.reload();
    });
}

// Nút gia hạn hợp đồng
function giaHan(id, form) {
    callApi(`/api/hop-dong/${id}/gia-han`, "put", formData(form), () => {
        alert("Gia hạn thành công");
        location.reload();
    });
}

// Nút gửi form chung: thêm, sửa, khóa, xóa rồi tải lại trang
function save(url, method, form) {
    callApi(url, method, form ? formData(form) : {}, () => {
        alert("Thành công");
        location.reload();
    });
}
