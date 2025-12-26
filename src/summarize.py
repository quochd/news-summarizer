from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

def summarize_articles(articles, api_key):
    # Khởi tạo LLM
    llm = ChatOpenAI(model="gpt-3.5-turbo", openai_api_key=api_key, temperature=0)
    
    # Tạo Prompt
    prompt = ChatPromptTemplate.from_template(
        "Tóm tắt nội dung sau bằng tiếng Việt trong 2 câu:\n\nTiêu đề: {title}\nNội dung: {text}"
    )
    
    # Tạo Chain đơn giản (LCEL)
    chain = prompt | llm | StrOutputParser()
    
    results = []
    for art in articles[:5]: # Giới hạn 5 bài để tránh quá tải
        try:
            summary = chain.invoke({"title": art['title'], "text": art['description']})
            results.append({
                "title": art['title'],
                "link": art['link'],
                "summary": summary
            })
        except Exception as e:
            print(f"Lỗi tóm tắt: {e}")
    return results