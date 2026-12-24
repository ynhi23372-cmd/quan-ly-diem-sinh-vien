import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Thông tin người tạo
CREATOR = "Hoàng Thị Yến Nhi"
MSSV = "045308002539"
CLASS = "AI79"

# #1. Tạo DataFrame điểm của 10 sinh viên
data = {
    "Ho_va_ten": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyen_can": [9.0, 8.5, 7.5, 9.5, 8.0, 7.0, 9.0, 8.0, 8.5, 9.5],
    "Giua_ky":    [8.0, 9.0, 7.0, 8.5, 8.0, 7.5, 9.0, 8.5, 8.0, 9.0],
    "Cuoi_ky":    [8.5, 8.0, 6.5, 9.0, 7.5, 6.0, 8.5, 7.5, 8.0, 9.5],
}
df = pd.DataFrame(data)

# #2. Tính điểm tổng kết: 20% chuyên cần + 30% giữa kỳ + 50% cuối kỳ
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
).round(2)

# #3. Xếp loại sinh viên
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# #4. Thống kê
diem_tb = df["Tong_ket"].mean()
sv_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sv_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = int((df["Tong_ket"] >= 5).sum())

# Giao diện Streamlit
st.set_page_config(page_title="Quản lý điểm sinh viên", page_icon="🎓", layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.caption("Ứng dụng minh họa quản lý điểm bằng Python, Pandas và Streamlit.")

st.subheader("Bảng điểm 10 sinh viên")
bang_hien_thi = df.rename(columns={
    "Ho_va_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại",
})
st.dataframe(bang_hien_thi, use_container_width=True, hide_index=True)

st.subheader("Thống kê của lớp")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm tổng kết trung bình", f"{diem_tb:.2f}")
c2.metric("Số sinh viên đạt (≥ 5)", f"{so_sv_dat}/{len(df)}")
c3.metric("Điểm cao nhất", f"{sv_cao_nhat['Tong_ket']:.2f}", sv_cao_nhat["Ho_va_ten"])
c4.metric("Điểm thấp nhất", f"{sv_thap_nhat['Tong_ket']:.2f}", sv_thap_nhat["Ho_va_ten"])

st.subheader("Tra cứu điểm theo sinh viên")
ten_sv = st.selectbox("Chọn một sinh viên", df["Ho_va_ten"].tolist())
sv = df[df["Ho_va_ten"] == ten_sv].iloc[0]

d1, d2, d3, d4, d5 = st.columns(5)
d1.metric("Chuyên cần", f"{sv['Chuyen_can']:.1f}")
d2.metric("Giữa kỳ", f"{sv['Giua_ky']:.1f}")
d3.metric("Cuối kỳ", f"{sv['Cuoi_ky']:.1f}")
d4.metric("Điểm tổng kết", f"{sv['Tong_ket']:.2f}")
d5.metric("Xếp loại", sv["Xep_loai"])

# #5. Trực quan hóa điểm tổng kết bằng biểu đồ cột Matplotlib
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(df["Ho_va_ten"], df["Tong_ket"])
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Họ và tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
ax.tick_params(axis="x", rotation=35)
ax.grid(axis="y", linestyle="--", alpha=0.35)
fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

# Thông tin người tạo ở cuối trang (chữ nhỏ)
st.divider()
st.markdown(
    f"<div style='text-align:center; font-size:12px; color:gray;'>"
    f"Người tạo: {CREATOR} | MSSV: {MSSV} | Lớp: {CLASS}"
    f"</div>",
    unsafe_allow_html=True,
)
