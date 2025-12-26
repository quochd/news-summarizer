import os
from dotenv import load_dotenv
from load_rss import load_rss
from filter_articles import filter_by_topic
from summarize import summarize_articles
from graph import create_pipeline_graph

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

def run_system():
    # 1. Thu thập
    urls = ["https://vnexpress.net/rss/khoa-hoc.rss", "https://vnexpress.net/rss/giao-duc.rss"]
    articles = load_rss(urls)
    
    # 2. Lọc
    keywords = ["AI", "Công nghệ", "Giáo dục"]
    filtered = filter_by_topic(articles, keywords)
    
    # 3. Tóm tắt (Kết nối LangSmith tự động qua biến môi trường)
    print(f"Đang xử lý {len(filtered)} bài viết phù hợp...")
    summaries = summarize_articles(filtered, api_key)
    
    # 4. Lưu kết quả
    os.makedirs("data", exist_ok=True)
    with open("data/summarized_news.txt", "w", encoding="utf-8") as f:
        for item in summaries:
            f.write(f"Tiêu đề: {item['title']}\nLink: {item['link']}\nTóm tắt: {item['summary']}\n\n")
    
    print("✅ Đã xuất file: data/summarized_news.txt")
    
    # 5. Vẽ sơ đồ luồng
    create_pipeline_graph()

if __name__ == "__main__":
    run_system()