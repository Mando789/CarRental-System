from Customer import Customer

class VipCustomer(Customer):
   
   """
   VIP customer class inherits Customer and applies special rates
   """

   def rent(self, is_vip=True):
        super().rent(is_vip)

   def inquire(self):
          super().inquire(is_vip=True)