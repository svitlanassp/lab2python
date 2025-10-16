from datetime import datetime

class Campaign:
    def __init__(self, name, budget, client, start_date, end_date):
        self.name = name
        self.__budget = budget
        self.client = client
        self.start_date = start_date
        self.end_date = end_date
        self.__status = "planning"

    @property
    def budget(self):
        return self.__budget

    @property
    def status(self):
        return self.__status

    @status.setter
    def status(self, new_status):
        if new_status in ["planning", "active", "completed", "cancelled"]:
            self.__status = new_status
        else:
            raise ValueError("Invalid status")

    def launch(self):
        self.__status = "active"
        return f"Campaign '{self.name}' launched!"

    def get_duration_weeks(self):
        return (self.end_date - self.start_date).days // 7

    def calculate_metrics(self):
        score = self.budget / 1000 + self.get_duration_weeks() * 10
        return f"'{self.name}' estimated performance score: {score}"

    def display_info(self):
        return (f"{self.__class__.__name__}: {self.name} | Status: {self.status} | Budget: {self.budget}"
                f"| Duration: {self.get_duration_weeks()} weeks")

    @staticmethod
    def current_quarter():
        month = datetime.now().month
        return f"Q{((month - 1) // 3) + 1}"
