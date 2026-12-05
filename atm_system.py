from dataclasses import dataclass

@dataclass
class Result:
    status: str
    cash: int
    remain: int

class ATM:
    def __init__(self, balance: int, daily_limit: int):
        self.balance = balance
        self.daily_limit = daily_limit

    def withdraw(self, amount: int) -> Result:
        # 故意註解掉負數防呆，觸發紅燈抓錯：
        #if amount <= 0:
        #    return Result("拒絕：金額無效", 0, self.balance)
        if amount > self.daily_limit:
            return Result("拒絕：超過上限", 0, self.balance)
        if amount > self.balance:
            return Result("拒絕：餘額不足", 0, self.balance)

        self.balance -= amount
        return Result("允許交易", amount, self.balance)
