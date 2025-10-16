from datetime import datetime

from Client import Client
from SocialMediaCampaign import SocialMediaCampaign
from OutdoorCampaign import OutdoorCampaign
from HybridCampaign import HybridCampaign
from Campaign import Campaign

if __name__ == "__main__":
    #  Клієнти
    client1 = Client("FashionStore", "Retail")
    client2 = Client("TechHub", "Electronics")

    # створення кампаній
    basic_campaign = Campaign("Basic Brand Awareness", 20000, client1, datetime(2025, 10, 20),datetime(2025, 11, 3))
    sm_campaign1 = SocialMediaCampaign("Summer Promo", 50000, client1, datetime(2025, 10, 21), datetime(2025, 11, 18),["Instagram", "Facebook"])
    sm_campaign2 = SocialMediaCampaign("Winter Sale", 30000, client1, datetime(2025, 10, 22), datetime(2025, 11, 12) ,["TikTok"])

    out_campaign = OutdoorCampaign("Billboard Campaign", 80000, client2, datetime(2025, 10, 23), datetime(2025, 12, 4),[])
    out_campaign.add_location("Khreshchatyk", 15000)
    out_campaign.add_location("Maidan", 25000)

    hybrid_campaign = HybridCampaign(
        "Mega Launch",120000, client1, datetime(2025, 10, 24),
        datetime(2026, 2, 19),["Instagram", "TikTok"],[{"name": "Odesa Center", "daily_traffic": 20000}]
    )

    client1.add_campaign(basic_campaign)
    client1.add_campaign(sm_campaign1)
    client1.add_campaign(sm_campaign2)
    client2.add_campaign(out_campaign)
    client1.add_campaign(hybrid_campaign)

    # демонстрація методів

    print(sm_campaign1.launch())
    print(sm_campaign2.launch())
    print(out_campaign.launch())
    print(hybrid_campaign.launch())

    sm_campaign1.add_ad("Check out our summer collection!")
    sm_campaign2.add_ad("Sale is coming!")
    hybrid_campaign.add_ad("Mega launch is here!")

    print("\n Metrics")
    campaigns = [sm_campaign1, sm_campaign2, out_campaign, hybrid_campaign]
    for c in campaigns:
        print(c.calculate_metrics())
        print("---")

    print("\n Clients` total budget among campaigns")
    print(f"{client1.name} budget: {client1.total_spend()}")
    print(f"{client2.name} budget: {client2.total_spend()}")

    print("\n Campaigns` info")
    all_campaigns = [basic_campaign, sm_campaign1, sm_campaign2, out_campaign, hybrid_campaign]
    for c in all_campaigns:
        print(c.display_info())

    print(f" \n Теперішній фінансовий квартал: {Campaign.current_quarter()}")



