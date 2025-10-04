from apscheduler.schedulers.blocking import BlockingScheduler

class JobScheduler:
    def __init__(self):
        self.scheduler= BlockingScheduler()

    def add_job(self,func,minutes=30):
        self.scheduler.add_job(func,"interval",minutes=minutes)

    def start(self):
        self.scheduler.start()