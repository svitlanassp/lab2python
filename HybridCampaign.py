from SocialMediaCampaign import SocialMediaCampaign
from OutdoorCampaign import OutdoorCampaign

class HybridCampaign(SocialMediaCampaign,OutdoorCampaign):
    def __init__(self, name, budget, client, start_date, end_date, platforms, locations):
        SocialMediaCampaign.__init__(self, name, budget, client, start_date, end_date, platforms)
        OutdoorCampaign.__init__(self, name, budget, client, start_date, end_date, locations)

    def calculate_metrics(self):
        social_metrics = SocialMediaCampaign.calculate_metrics(self)
        outdoor_metrics = OutdoorCampaign.calculate_metrics(self)
        return f"Hybrid campaign metrics: \n Social metrics: {social_metrics} \n Outdoor metrics: {outdoor_metrics}"

