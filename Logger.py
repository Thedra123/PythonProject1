from collections import defaultdict

import  time

class LogAudio:
    def __init__(self):
        self.open_counts = defaultdict(int)
        self.listen_times = defaultdict(float)

    def log_open(self, filename):
        self.open_counts[filename] +=1

    def log_listen(self, filename, seconds):
        self.listen_times[filename]+= seconds


    def summary(self):
        print("\n Log Xulasesi")
        for filename in self.open_counts:
            print(f"File:{filename}")
            print(f"Acilma sayi {self.open_counts[filename]}")
            print(f"Dinleme muddeti: {self.listen_times[filename]:.2f} saniye")

        if self.open_counts:
            most_opened = max(self.open_counts, key=self.open_counts.get)
            print(f"\n en cox acilan file: {most_opened}({self.open_counts[most_opened]} defe")

        if self.listen_times:
            most_listened = max(self.listen_times, key=self.listen_times.get)
            print(f" En cox dinlenen file: {most_listened}({self.listen_times[most_listened]} defe")


