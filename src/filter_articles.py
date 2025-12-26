def filter_by_topic(articles, keywords):
    filtered = [
        art for art in articles 
        if any(key.lower() in (art['title'] + art['description']).lower() for key in keywords)
    ]
    return filtered