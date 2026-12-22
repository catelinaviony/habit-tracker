class Habit:
    def __init__(self, name):
        self.name = name
        self.completed_dates = []

    def mark_completed(self, date):
        if date not in self.completed_dates:
            self.completed_dates.append(date)

    def is_completed(self, date):
        return date in self.completed_dates