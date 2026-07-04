from rest_framework import serializers

from .models import Product, downloadexcel,reporttoday,agent,chat


class ChatSerializer(serializers.ModelSerializer):
    class Meta:
        model = chat
        fields = '__all__'
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

class DownloadExcelSerializer(serializers.ModelSerializer):
    class Meta:
        model = downloadexcel
        fields = '__all__'

class ReportTodaySerializer(serializers.ModelSerializer):
    class Meta:
        model = reporttoday
        fields = '__all__'
class AgentSerializer(serializers.ModelSerializer):
    class Meta:
        model = agent
        fields = '__all__'



class AccountSerializer(serializers.Serializer):
    AccountNo = serializers.CharField()
    AccountType = serializers.CharField(allow_blank=True, allow_null=True)
    Name = serializers.CharField()
    PreviousBalance = serializers.DecimalField(max_digits=10, decimal_places=2)
    OpenDate = serializers.CharField()
    Mobile = serializers.CharField(allow_blank=True, allow_null=True)
    AgentName = serializers.CharField()

    # downloadexcel-only fields (optional)
    PresentBalance = serializers.DecimalField(
        max_digits=10, decimal_places=2, required=False
    )
    Today = serializers.CharField(required=False)
    Time = serializers.CharField(required=False)
    Recieved = serializers.DecimalField(
        max_digits=10, decimal_places=2, required=False
    )

