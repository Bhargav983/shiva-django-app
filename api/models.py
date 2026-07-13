from django.db import models
from django.db.models.functions import Lower

# Create your models here.


class Product(models.Model):
    AccountNo = models.CharField(max_length=200, null=False, blank=False,default="")
    AccountType = models.CharField(max_length=200, null=True, blank=True,default="")
    Name = models.CharField(max_length=200, null=False, blank=False,default="")
    PreviousBalance=models.DecimalField(max_digits=10, decimal_places=2,default=0)
    OpenDate=models.CharField(max_length=50, null=False, blank=False,default="")
    Mobile=models.CharField(max_length=50, null=True, blank=True,default="")
    AgentName=models.CharField(max_length=50, null=False, blank=False,default="")
    def __str__(self):
        return self.AccountNo
class downloadexcel(models.Model):
    # RecieptNo = models.CharField(max_length=50, null=False, blank=False,default=0)
    AccountNo = models.CharField(max_length=200, null=False, blank=False,default="")
    AccountType = models.CharField(max_length=200, null=True, blank=True,default="")
    Name = models.CharField(max_length=200, null=False, blank=False,default="")
    PreviousBalance=models.DecimalField(max_digits=10, decimal_places=2,default=0)
    OpenDate=models.CharField(max_length=50, null=False, blank=False,default="")
    Mobile=models.CharField(max_length=50, null=True, blank=True,default="")
    AgentName=models.CharField(max_length=50, null=False, blank=False,default="")
    PresentBalance=models.DecimalField(max_digits=10, decimal_places=2,default=0)
    Today=models.CharField(max_length=50, null=False, blank=False,default="")
    Time = models.CharField(max_length=50, null=False, blank=False,default="")
    Recieved=models.DecimalField(max_digits=10, decimal_places=2,default=0)
    id = models.AutoField(primary_key=True)
    def __str__(self):
        return self.AccountNo

class reporttoday(models.Model):
    AccountNo = models.CharField(max_length=200, null=False, blank=False,default="")
    AccountType = models.CharField(max_length=200, null=False, blank=False,default="")
    Name = models.CharField(max_length=200, null=False, blank=False,default="")
    Recieved=models.DecimalField(max_digits=10, decimal_places=2,default=0)
    OpenDate=models.CharField(max_length=50, null=False, blank=False,default="")
    Mobile=models.CharField(max_length=50, null=True, blank=False,default="")
    AgentName=models.CharField(max_length=50, null=False, blank=False,default="")
    def __str__(self):
        return self.AccountNo


class agent(models.Model):
    first_name=models.CharField(max_length=50, null=False, blank=False,default="")
    last_name=models.CharField(max_length=50, null=False, blank=False,default="")
    username=models.CharField(max_length=200, null=False, blank=False,default="")
    email=models.CharField(max_length=200, null=False, blank=False,default="")
    mobile=models.CharField(max_length=50, null=True, blank=False,default="")
    password=models.CharField(max_length=50, null=True, blank=False,default="")
    date_joined=models.CharField(max_length=50, null=True, blank=False,default="")
    is_admin=models.CharField(max_length=50, null=True, blank=False,default="0")
    is_login=models.CharField(max_length=50, null=True, blank=False,default="false")
    is_logout=models.CharField(max_length=50, null=True, blank=False,default="true")
    bank=models.CharField(max_length=100, null=False, blank=False,default="")
    agentPrinterCode=models.CharField(max_length=25,null=True,blank=True,default="")
    subscription_date = models.CharField(max_length=100, null=True, blank=True)
    subscription_period = models.CharField(max_length=100, null=True, blank=True)
    license_end_date = models.CharField(max_length=50, null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(Lower("username"), name="agent_username_ci_unique"),
            models.UniqueConstraint(Lower("email"), name="agent_email_ci_unique"),
            models.UniqueConstraint(fields=["mobile"], name="agent_mobile_unique"),
        ]
    
    def _str_(self):
        return self.first_name
        
class chat(models.Model):
    fname=models.CharField(max_length=50, null=False, blank=False,default="")
    tname=models.CharField(max_length=50, null=False, blank=False,default="")
    msg=models.CharField(max_length=200, null=False, blank=False,default="")
    dt=models.CharField(max_length=50, null=False, blank=False,default="Today")
    def __str__(self):
        return self.fname



from django.contrib.auth.hashers import make_password, check_password


class admindata(models.Model):
    
    first_name=models.CharField(max_length=50, null=False, blank=False,default="")
    last_name=models.CharField(max_length=50, null=False, blank=False,default="")
    username=models.CharField(max_length=200, null=False, blank=False,default="")
    email=models.CharField(max_length=200, null=False, blank=False,default="")
    mobile=models.CharField(max_length=50, null=True, blank=False,default="")
    password=models.CharField(max_length=200, null=True, blank=False,default="")

    def save(self, *args, **kwargs):
        # Hash password if not already hashed
        if self.password and not self.password.startswith("pbkdf2_"):
            self.password = make_password(self.password)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.first_name

class SubscriptionHistory(models.Model):
    agent = models.ForeignKey(
        agent, 
        on_delete=models.CASCADE,   # REQUIRED argument
        related_name="subscriptions"
    )    
    subscription_date = models.CharField(max_length=100, null=True, blank=True)
    subscription_period = models.CharField(max_length=100, null=True, blank=True)
    license_end_date = models.CharField(max_length=50, null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)

    def __str__(self):
        return f"{self.agent.first_name} - {self.created_at}"

    