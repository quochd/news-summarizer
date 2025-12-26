import feedparser

def load_rss(urls):
    all_articles = []
    for url in urls:
        feed = feedparser.parse(url)
        for entry in feed.entries:
            all_articles.append({
                "title": entry.title,
                "link": entry.link,
                "description": getattr(entry, 'summary', entry.description)
            })
    return all_articles