from Campaign import Campaign

class SocialMediaCampaign(Campaign):
    def __init__(self, name, budget, client, start_date, end_date, platforms):
        Campaign.__init__(self,name,budget,client,start_date, end_date)
        self.platforms = platforms
        self.ads = []

    def add_platform(self, platform):
        self.platforms.append(platform)

    def add_ad(self,content):
        self.ads.append(content)

    def calculate_metrics(self):
        total_views = len(self.ads)*10000*len(self.platforms)
        average_click_rate = min(5.0, max(1.0, self.budget / 20000))
        total_clicks = int(total_views * (average_click_rate / 100))
        ctr = round((total_clicks / total_views) * 100, 2)
        return f"'{self.name}'. Clicks: {total_clicks}. Views: {total_views}. CTR: {ctr}."
