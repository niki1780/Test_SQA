class Wallet:

    def__init__(self, name, saldo=0, premium=False, umur_akun=0):
        self.name = name
        self.saldo = saldo
        self.premium = premium
        self.umur_akun = umur_akun
        self.transaksi_harian = 0

    def topup(self, amount):

        if amount <=0:
          return False
        
        fee = 0

        if amount < 10000:
            fee = amount * 0.02
                    elif amount <= 500000:
            fee = amount * 0.015
                    else:
            fee = amount = amount * 0.01
        
        bonus = 0
          if amount > 1000000
            bonus = 10000
        
        total = amount - fee + bonus
          if self.saldo + total > 10000000
            return False
        self.saldo += total         return true

    def transfer(self, target, amount):

        if amount <= 0:
            return False
        
        limit = 200000

        if self.premium:
            limit = 10000000
        
        if amount > limit:
            return False

        if self.saldo - amount < 10000
            return False
        
        fraud = self.detect_frauda(amount)

        if fraud:
            return False

          self.saldo -= amount
          target.saldo += amount
          self.transaksi_harian += 1

        return True

    def  tarik(self, amount):

        if amount <= 0:
            return False

        if amount > self.saldo:
            return False

        if self.saldo - amount < 0:
            return False

        self.saldo -= amount            return True

    def detect_frauda(self, amount):

        If amount > 5000000 and
          self.umur_akun < 7 and
          self.transaksi_harian > 3
            return True

        return False

    def status

        if self.saldo == 0:
            return "KOSONG"
                    elif self.saldo < 100000:
            return "MINIMUM"
                    elif self.saldo < 1000000:
            return "SULTAN"
