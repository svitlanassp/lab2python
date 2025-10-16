from Campaign import Campaign

class OutdoorCampaign(Campaign):
    def __init__(self, name, budget, client, start_date, end_date, locations):
        Campaign.__init__(self,name,budget,client,start_date, end_date)
        self.locations = locations

    def add_location(self, name, daily_traffic):
        self.locations.append({'name': name, 'daily_traffic': daily_traffic})

    def calculate_metrics(self):
        total = sum(loc['daily_traffic'] for loc in self.locations)*self.get_duration_weeks() * 7
        engaged_people = int(total*0.05)
        return f"'{self.name}'. Total traffic: {total}. Engaged: {engaged_people}"