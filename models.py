class NewsArticle:
    def __init__(self, title, desc, url):
        self.title = title
        self.desc = desc
        self.url = url

    # This handles missing data (Unit 2: Logic)
    def clean_data(self):
        if not self.desc:
            self.desc = "No description available for this article."