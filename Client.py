class Client:
    def __init__(self, name, industry):
        self.name = name
        self.industry = industry
        self.campaigns = []

    def add_campaign(self, campaign):
        self.campaigns.append(campaign)

    def total_spend(self):
        return sum(c.budget for c in self.campaigns)

    def __str__(self):
        return f"Client: {self.name} ({self.industry})"



