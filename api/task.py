import threading
import time
from .models import *
from datetime import datetime
from django.utils import timezone
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync

def print_every_5_seconds():
    channel_layer = get_channel_layer()

    while True:        
        all_agents = agent.objects.all()
        for a in all_agents:            
            if not a.license_end_date:
                continue
            
            try:
                agent_end_date = datetime.strptime(a.license_end_date, "%d-%m-%Y").date()
            except:
                continue

            today = timezone.now().date()

            if agent_end_date < today:                                                            
                latest_history = SubscriptionHistory.objects.filter(agent=a).order_by("-id").first()

                if latest_history:                    
                    try:
                        history_sub_date = datetime.strptime(latest_history.subscription_date, "%d-%m-%Y").date()
                    except:
                        continue

                    if history_sub_date >= agent_end_date:                        
                        a.subscription_date = latest_history.subscription_date
                        a.subscription_period = latest_history.subscription_period
                        a.license_end_date = latest_history.license_end_date
                        a.save()

                        async_to_sync(channel_layer.group_send)(
                            'agent_updates',
                            {
                                'type': 'agent_updated',
                                'agent_id': a.id,
                                'subscription_date': a.subscription_date,
                                'subscription_period': a.subscription_period,
                                'license_end_date': a.license_end_date
                            }
                        )

                        print(f"Updated agent {a.id} subscription.")
        

        time.sleep(1)  


def start_thread():
    printer_thread = threading.Thread(target=print_every_5_seconds)
    printer_thread.daemon = True
    printer_thread.start()
