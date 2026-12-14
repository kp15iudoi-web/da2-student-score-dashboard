# DA2 – Dashboard quản lý điểm sinh viên

Dữ liệu mẫu và công thức điểm theo tài liệu: 10% chuyên cần + 20% bài tập + 30% giữa kỳ + 40% cuối kỳ. Xếp loại: Kém, Yếu, Trung bình, Khá, Giỏi; đạt khi tổng kết từ 4.0.

## Chạy bằng PyCharm (Windows)
1. Mở thư mục dự án trong PyCharm.
2. Terminal: `python -m venv .venv`
3. Kích hoạt: `.venv\\Scripts\\activate`
4. Cài: `pip install -r requirements.txt`
5. Chạy: `uvicorn main:app --reload`
6. Mở http://127.0.0.1:8000

## File chính
- `main.py`: FastAPI và các route.
- `data_service.py`: đọc, làm sạch, tính điểm, lọc, thống kê.
- `charts.py`: Seaborn PNG và Plotly HTML.
- `data/scores.csv`: dữ liệu mẫu có thể thay bằng dữ liệu của bạn.
- `templates/dashboard.html`, `static/style.css`: giao diện.

API: `/api/summary`, `/api/students`, `/docs`.
