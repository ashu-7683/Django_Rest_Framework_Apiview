from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from app.serializers import *

class StudentCRUD(APIView):
    def get(self,request,pk=None):
        if pk==None:
            QSLTO=Student.objects.all()
            SJO=StudentMS(QSLTO,many=True)
            return Response(SJO.data)
        else:
            SO=Student.objects.get(pk=pk)
            JO=StudentMS(SO)
            return Response(JO.data)
    def post(self,request):
        SDO=StudentMS(data=request.data)
        if SDO.is_valid():
            SDO.save()
            return Response({'success':'Data is Created'})
        return Response({'failed':'data is not created'}) 
    
    def put(self,request,pk):
        JD=request.data
        SO=Student.objects.get(pk=pk)
        SDO=StudentMS(SO,data=JD)
        if SDO.is_valid():
            SDO.save()
            return Response({'success':'Data is Updated'})
        return Response({'failed':'data is not Updated'})
    def patch(self,request,pk):
        JD=request.data
        SO=Student.objects.get(pk=pk)
        SDO=StudentMS(SO,data=JD,partial=True)
        if SDO.is_valid():
            SDO.save()
            return Response({'success':'Data is Partially Updated'})
        return Response({'failed':'data is not Partially Updated'})
    def delete(self,request,pk):
        SO=Student.objects.get(pk=pk)
        SO.delete()
        return Response({'success':'Data is Deleted'})