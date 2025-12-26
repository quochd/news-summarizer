

```markdown
# 📰 News Summarizer using LangChain

## 1. Giới thiệu
Dự án xây dựng hệ thống tự động thu thập và tóm tắt tin tức theo chủ đề
từ các nguồn RSS. Hệ thống sử dụng LangChain để xử lý ngôn ngữ tự nhiên,
LangGraph để mô hình hóa pipeline và LangSmith để theo dõi quá trình xử lý.

---

## 2. Công nghệ sử dụng
- LangChain 
- LangChain OpenAI 
- LangGraph 
- LangSmith 
- OpenAI GPT
- Python >=3.9

---

## 3. Kiến trúc hệ thống
```

RSS → Load dữ liệu → Lọc theo chủ đề → Tóm tắt → Lưu file

````

---

## 4. Cài đặt và chạy project

### Bước 1: Tạo môi trường ảo (khuyến nghị)
**Windows **
```bash
python -m venv venv
venv\Scripts\activate
````

** macOS / Linux**
```bash
python3 -m venv venv
source venv/bin/activate
```

> Môi trường ảo giúp tránh xung đột với các thư viện Python khác.

---

### Bước 2: Cài đặt thư viện

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Kiểm tra nhanh:

```bash
python -c "import langchain, langgraph, langsmith, openai, feedparser; print('Libraries OK')"
```

---

### Bước 3: Cấu hình biến môi trường

Tạo file `.env` ở thư mục gốc project (`news-summarizer/.env`) với nội dung:

```env
OPENAI_API_KEY=your_openai_api_key_here

# LangSmith (không bắt buộc)
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your_langsmith_api_key_here
LANGCHAIN_PROJECT=news-summarizer
```

> Nếu không có LangSmith, chương trình vẫn chạy bình thường.

---

### Bước 4: Chạy chương trình

```bash
python src/main.py
```

Nếu thành công, terminal sẽ hiển thị:

```
✅ Hoàn thành! Đã lưu file summarized_news.txt
```

* File tóm tắt tin tức: `data/summarized_news.txt`
* Pipeline graph: `pipeline_graph.html`

---

## 5. Cấu trúc thư mục

```
news-summarizer/
│
├── src/
│   ├── main.py
│   ├── load_rss.py
│   ├── filter_articles.py
│   ├── summarize.py
│   └── graph.py
│
├── data/
│   └── summarized_news.txt
│
├── requirements.txt
└── README.md
```

---

## 6. Lưu ý

* LangChain thay đổi nhanh, phiên bản mới nhất có thể thay đổi import → luôn kiểm tra version.
* Nếu gặp lỗi `ModuleNotFoundError` hoặc `ImportError`, hãy kiểm tra môi trường ảo và cài đúng version trong `requirements.txt`.
* API OpenAI cần có kết nối Internet và API key hợp lệ.

---

## 7. Hạn chế & hướng phát triển

### Hạn chế

* Lọc chủ đề còn đơn giản (keyword-based)
* Phụ thuộc chất lượng RSS

### Hướng phát triển

* Hỗ trợ nhiều chủ đề và xuất CSV / Dashboard
* Đánh giá tự động chất lượng tóm tắt
* Thêm giao diện web hoặc chatbot để xem tin tức

---

## 8. Kết luận

Dự án đáp ứng yêu cầu:

* Thu thập tin tức tự động
* Tóm tắt bằng LLM
* Có LangChain, LangGraph, LangSmith
* Dễ chạy, dễ mở rộng

```


