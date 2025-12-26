import os
from dotenv import load_dotenv
from langsmith import Client
from langsmith.evaluation import evaluate
from summarize import summarize_articles

# 1. Load môi trường
load_dotenv()
client = Client()

# 2. Hàm bọc logic tóm tắt
def summary_target(inputs: dict):
    # Lấy text từ input của Dataset
    text = inputs.get("input_text", "")
    
    # Giả lập article format cho hàm summarize_articles
    mock_articles = [{
        "title": "Test News",
        "description": text,
        "link": "https://test.com"
    }]
    
    # Gọi hàm summarize từ project của bạn
    results = summarize_articles(mock_articles, os.getenv("OPENAI_API_KEY"))
    return {"output": results[0]["summary"] if results else "N/A"}

# 3. Định nghĩa tiêu chí chấm điểm (Evaluator)
# Bạn có thể tự viết hàm chấm điểm đơn giản hoặc dùng LLM để chấm
def check_length(run, example):
    # Kiểm tra xem bản tóm tắt có ngắn hơn văn bản gốc không
    prediction = run.outputs.get("output", "")
    reference = example.inputs.get("input_text", "")
    score = 1 if len(prediction) < len(reference) else 0
    return {"key": "shorter_than_original", "score": score}

# 4. Chạy kiểm thử (Evaluation)
def run_unit_test():
    dataset_name = "News_Summarization_V1"
    
    # Kiểm tra và tạo Dataset nếu chưa có
    if not client.has_dataset(dataset_name=dataset_name):
        dataset = client.create_dataset(dataset_name=dataset_name)
        client.create_examples(
            inputs=[
                {"input_text": "AI đang phát triển rất nhanh và thay đổi mọi ngành nghề từ y tế đến giáo dục."},
                {"input_text": "Kỳ thi tốt nghiệp năm nay sẽ có nhiều thay đổi về cấu trúc đề thi trắc nghiệm."}
            ],
            outputs=[
                {"label": "AI thay đổi đa ngành."},
                {"label": "Thay đổi cấu trúc thi tốt nghiệp."}
            ],
            dataset_id=dataset.id,
        )

    print(f"🚀 Đang chạy Unit Test trên dataset: {dataset_name}...")
    
    # Sử dụng hàm evaluate mới nhất của LangSmith
    results = evaluate(
        summary_target, # Hàm mục tiêu cần test
        data=dataset_name, # Tên dataset
        evaluators=[check_length], # Các hàm đánh giá
        experiment_prefix="Summary-Validation",
    )
    print("✅ Hoàn tất! Dữ liệu đã được đẩy lên LangSmith.")

if __name__ == "__main__":
    run_unit_test()