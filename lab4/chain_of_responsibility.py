class Approver:
    def __init__(self, nextApprover=None):
        self.nextApprover = nextApprover

    def setNext(self, nextApprover):
        self.nextApprover = nextApprover
        return nextApprover

    def approve(self, amount):
        if self.nextApprover is not None:
            return self.nextApprover.approve(amount)
        return f"Заявка на {amount} руб. отклонена: превышен лимит"


class TeamLead(Approver):
    def approve(self, amount):
        if amount <= 10000:
            return f"Тимлид одобрил заявку на {amount} руб."
        return super().approve(amount)


class Manager(Approver):
    def approve(self, amount):
        if amount <= 50000:
            return f"Менеджер одобрил заявку на {amount} руб."
        return super().approve(amount)


class Director(Approver):
    def approve(self, amount):
        if amount <= 200000:
            return f"Директор одобрил заявку на {amount} руб."
        return super().approve(amount)
