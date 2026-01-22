from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
import random
def dashboard_page(request):
    return render(request, "dashboard/dashboard.html")
class DashboardAPIView(APIView):
    def get(self,request):
        return Response({
            "total_orders": random.randint(100, 150),
            "pending_orders": random.randint(10, 50),
        })