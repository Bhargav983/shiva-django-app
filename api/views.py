from itertools import product
from django.shortcuts import render, redirect
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.http import HttpResponse

from .models import Product, agent, chat, downloadexcel, reporttoday, admindata,SubscriptionHistory
from .serializers import AgentSerializer, ChatSerializer, DownloadExcelSerializer, ProductSerializer, ReportTodaySerializer
import requests
from django.shortcuts import render
import json
from openpyxl import load_workbook
from json2html import *
from django.contrib.auth.models import User, auth
from django.contrib import messages
import datetime
import json
fn= None
agentName=None
# Create your views here.

base_url = 'http://103.160.145.46:8080'


"""@api_view(['GET'])
def apiOverview(request):
    api_urls = {
        'List': '/product-list/',
        'Detail View': '/product-detail/<int:id>/',
        'Create': '/product-create/',
        'Update': '/product-update/<int:id>/',
        'Delete': '/product-detail/<int:id>/',
    }
    return Response(api_urls);
"""

# Save Mobile 
@api_view(['POST'])
def saveMobile(request):
    try:
        serializer = AgentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
        return Response(serializer.data)
    except Exception as e:
        return Response("Error in Posting the data");



@api_view(['POST'])
def reportInsert(request):
    serializer = ReportTodaySerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()

    return Response(serializer.data)

@api_view(['DELETE'])
def deleteAll(request):
    reporttodays = reporttoday.objects.all()
    reporttodays.delete()
    # serializer = DownloadExcelSerializer(downloadExcels, many=True)
    return Response("Deleted")

@api_view(['GET'])
def ShowAcAll(request):
    downloadExcels = downloadexcel.objects.values('AccountNo').distinct()
    serializer = DownloadExcelSerializer(downloadExcels, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def ShowReportAll(request): 
    reporttodays = reporttoday.objects.all()
    serializer = ReportTodaySerializer(reporttodays, many=True)
    return Response(serializer.data)
    # return Response("In Progress")

# Saving Data 

# @api_view(['POST'])
# def saveinsertform(request):
#     try:
#         serializer = DownloadExcelSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#         return Response(serializer.data)
#     except Exception as e:
#         return Response("Error in Posting the data");

@api_view(['POST'])
def saveinsertform(request):
    try:
        print("=" * 50)
        print("SAVE INSERT HIT")
        print("REQUEST DATA:", request.data)
        print("=" * 50)

        serializer = DownloadExcelSerializer(data=request.data)

        if serializer.is_valid():
            obj = serializer.save()

            print("SAVED SUCCESSFULLY")
            print("ID =", obj.id)

            return Response(serializer.data)

        print("VALIDATION FAILED")
        print(serializer.errors)

        return Response(
            {
                "status": "validation_failed",
                "errors": serializer.errors
            },
            status=400
        )

    except Exception as e:
        import traceback

        traceback.print_exc()

        print("SAVE ERROR =", str(e))

        return Response(
            {
                "status": "error",
                "message": str(e)
            },
            status=500
        )
@api_view(['GET'])
def ShowsaveAll(request):
    downloadExcels = downloadexcel.objects.all()
    serializer = DownloadExcelSerializer(downloadExcels, many=True)
    return Response(serializer.data)


# @api_view(['GET'])
# def ViewSaved(request, pk):
#     try:
#         print("pk=",pk)
#         # downloadExcels = downloadexcel.objects.get(AccountNo=pk)  
#         downloadExcels = downloadexcel.objects.filter(AccountNo=pk)
#         serializer = DownloadExcelSerializer(downloadExcels, many=True)
#         return Response(serializer.data)
#     except Exception as e:
#         return Response("Account doesnt exist in database");
@api_view(['GET'])
def ViewSaved(request, pk, agentName):
    try:
        print("pk =", pk, "agentName =", agentName)

        # Filter by both AccountNo and AgentName
        downloadExcels = downloadexcel.objects.filter(AccountNo=pk, AgentName=agentName)

        if not downloadExcels.exists():
            return Response(
                {"message": f"No records found for AccountNo '{pk}' and AgentName '{agentName}'"},
                status=404
            )

        serializer = DownloadExcelSerializer(downloadExcels, many=True)
        return Response(serializer.data)

    except Exception as e:
        return Response({"error": str(e)}, status=500)


@api_view(['GET'])
def ViewUser(request, pk):
    try:        
        agents = agent.objects.filter(username=pk)        
        serializer = AgentSerializer(agents, many=True)
        # print("REQUEST HIT USER_DETAIL")
        # print(request.headers)
        return Response(serializer.data)
    except Exception as e:
        return Response("Account doesnt exist in database")

# 'product-list/', views.ShowAll, name='product-list'
@api_view(['GET'])
def ShowAccounts(request, pk):
    try:
        print("pk=",pk)
        products = Product.objects.filter(AgentName=pk) 
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)
    except Exception as e:
        return Response("Accounts doesnt exist in database");
@api_view(['GET'])
def ViewSavedUser(request, pk):
    try:
        print("pk=",pk)
        downloadExcels = downloadexcel.objects.filter(AgentName=pk)
        serializer = DownloadExcelSerializer(downloadExcels, many=True)
        return Response(serializer.data)
    except Exception as e:
        return Response("Account doesnt exist in database");
# Product realeted - upload Excel 


# 
# def deleteDownloadExcel(request, pk):
#         downloadExcels = downloadexcel.objects.filter(AgentName=pk) 
#         serializer = DownloadExcelSerializer(downloadExcels, many=True)
#         downloadExcels.delete()
#         # downloadExcels = downloadexcel.objects.filter(AccountNo=pk)
#         # serializer = DownloadExcelSerializer(downloadExcels, many=True)
#         # for p in products:
#         #     p.delete() 
#         return Response("Deleted from downloadExcel")
@api_view(['DELETE'])
def deleteDownloadExcel(request, pk):
    downloadExcels = downloadexcel.objects.filter(AgentName=pk)

    if not downloadExcels.exists():
        return Response(
            {"message": f"No records found for AgentName {pk}"},
            status=status.HTTP_404_NOT_FOUND
        )

    deleted_count, _ = downloadExcels.delete()
    return Response(
        {"message": f"Deleted {deleted_count} record(s) for AgentName {pk}"},
        status=status.HTTP_200_OK
    )
# @api_view(['DELETE'])
# def deleteProduct1(request, pk):
#         products = Product.objects.filter(AgentName=pk) 
#         serializer = ProductSerializer(products, many=True)
#         products.delete()
#         # downloadExcels = downloadexcel.objects.filter(AccountNo=pk)
#         # serializer = DownloadExcelSerializer(downloadExcels, many=True)
#         # for p in products:
#         #     p.delete() 
#         return Response("Deleted from api_product")


@api_view(['DELETE'])
def deleteProduct1(request, pk):
    products = Product.objects.filter(AgentName=pk)

    if not products.exists():
        return Response(
            {"message": f"No records found for AgentName {pk}"},
            status=status.HTTP_404_NOT_FOUND
        )

    deleted_count, _ = products.delete()
    return Response(
        {"message": f"Deleted {deleted_count} record(s) for AgentName {pk}"},
        status=status.HTTP_200_OK
    )

@api_view(['GET'])
def ShowAll(request):
    products = Product.objects.all()
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)  

@api_view(['GET'])
def ShowChat(request):
    chats = chat.objects.all()
    serializer = ChatSerializer(chats, many=True)
    return Response(serializer.data) 


@api_view(['POST'])
def chatLoginUpdate(request,pk):
    agents=agent.objects.get(username=pk)
    serializer = AgentSerializer(instance=agents, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

# @api_view(['GET'])
# def ViewProduct(request, pk):
#     try:
#         product = Product.objects.get(AccountNo=pk)
#         serializer = ProductSerializer(product, many=False)
#         return Response(serializer.data)
#     except Exception as e:
#         content="Account doesnt exist in database"
#         return Response(content, status=status.HTTP_404_NOT_FOUND);

@api_view(['GET'])
def ViewProduct(request, pk):
    try:
        product = Product.objects.filter(AccountNo=pk)
        serializer = ProductSerializer(product, many=True)
        return Response(serializer.data)
    except Exception as e:
        content="Account doesnt exist in database"
        return Response(content, status=status.HTTP_404_NOT_FOUND);

@api_view(['POST'])
def CreateProduct(request):
    serializer = ProductSerializer(data=request.data)

    try:
        if serializer.is_valid(raise_exception=True):   # 👈 this forces DRF to raise proper exceptions
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
    except Exception as e:
        import traceback
        traceback.print_exc()   # 👈 will show full error in terminal
        return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)


# @api_view(['POST'])
# def CreateProduct(request):
#     serializer = ProductSerializer(data=request.data)

#     if serializer.is_valid():
#         serializer.save()

#     return Response(serializer.data)
    #     return Response(serializer.data, status=status.HTTP_201_CREATED)
    # else:
    #     return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST) Createchat

@api_view(['POST'])
def Createchat(request):
    serializer = ChatSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()

    return Response(serializer.data)


@api_view(['POST'])
def updateProduct(request, pk):
    product = Product.objects.get(id=pk)
    serializer = ProductSerializer(instance=product, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    # else: , status=status.HTTP_201_CREATED
    #     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def deleteProduct(request, pk):
    # reporttodays = reporttoday.objects.all()
    # reporttodays.delete()
    product = reporttoday.objects.get(AccountNo=pk)
    product.delete()

    return Response('Items delete successfully!')

@api_view(['GET'])
def deleteReport(request, pk):
    try:
        product = reporttoday.objects.get(AccountNo=pk)
        product.delete()

        return Response('Items delete successfully!')
    except Exception  as e:
        return Response("No Data");



def regform(request):
    return render(request,'registration.html')

def saveinsert(request):
    if request.method == 'POST':

        print('In Save insert form',request.POST)
        AccountNo=request.POST['AccountNo']
        AccountType=request.POST['AccountType']
        Name=request.POST['Name']
        PreviousBalance=request.POST['PreviousBalance']
        OpenDate=request.POST['OpenDate']
        Mobile=request.POST['Mobile']
        AgentName = request.POST['AgentName']
        Recieved = request.POST['Recieved']
        PresentBalance=(float(PreviousBalance)+float(Recieved))
        x = str(datetime.datetime.now())
        dt=x.split(" ")
        print(dt[0])
        time= dt[1].split(".")
        print(time[0])

        Today = dt[0]
        Time=time[0]

        data={
            "AccountNo": int(AccountNo),
            "AccountType": AccountType, 
            "Name":Name, 
            "PreviousBalance": float(PreviousBalance), 
            "OpenDate": OpenDate, 
            "Mobile": Mobile, 
            "AgentName":AgentName, 
            "Recieved": float(Recieved),
            "PresentBalance":PresentBalance,
            "Today":Today,
            "Time":Time
            
        }
        data_show=json.dumps(data, indent = 20) 
        print("data=",data_show)
        headers={'Content-Type':'application/json'}
        read=requests.post(base_url+'/save-insert/',json=data,headers=headers)
        print('post status=',read)
        return render(request,'saveRecieved.html')
    else:
        return render(request,'saveRecieved.html')


def uploadExcel(request):
    if "GET" == request.method:
        check=2
        return render(request, 'uploadExcel.html', {})
    else:
        print("We will delete and then upload")
        checkDelete=0
        global agentName
        print("agentName=",agentName)
        try:
            url=base_url+'/del-product/'+agentName
            x = requests.delete(url)
            print('deleted from api product db')
            url=base_url+'/del-downloadexcel/'+agentName
            print('deleted from api downloadexcel db')
            y= requests.delete(url)
            checkDelete=1
        except Exception  as e:
            checkDelete=0
        if checkDelete==1 :
            
            print('in Upload Excel agent Name',agentName)
            check=0
            try:
                messages.info(request,'Please wait data is getting inserted')
                excel_file = request.FILES["excel_file"]
                # fn1=str(excel_file).split(".")
                print("excel_file",excel_file)
                # print("Split name=",fn1[1])
                if str(excel_file).find('.xlsx') != -1:
                    print(".xlsx found")
                    wb = load_workbook(excel_file)

                    # getting a particular sheet by name out of many sheets
                    worksheet = wb["Sheet1"]
                    print(worksheet)

                    excel_data = list()
                    # iterating over the rows and
                    # getting value from each cell in row
                    for row in worksheet.iter_rows():
                        row_data = list()
                        for cell in row:
                            row_data.append(str(cell.value))
                        excel_data.append(row_data)

                    # Upload to db through API
                    print("No of rows=",worksheet.max_row)
                    
                    for i in range(1,(worksheet.max_row)):
                        # print(excel_data[i][0],excel_data[i][1],excel_data[i][2],excel_data[i][3],excel_data[i][4],excel_data[i][5],)
                        data={
                            "AccountNo": excel_data[i][0],"AccountType":excel_data[i][1],"Name":excel_data[i][2],"PreviousBalance":excel_data[i][3],
                            "OpenDate":excel_data[i][4],"Mobile":excel_data[i][5],"AgentName":agentName,"id":1
        ,
                        }
                        print("upload Excel data=",data)
                        headers={'Content-Type':'application/json'}
                        read=requests.post(base_url+'/product-create/',json=data,headers=headers)                           
                    check=1
                    checkdata={
                        "check":check
                    }
                    print('str compare value=',str(excel_file).find('.txt'))
                # if (str(excel_file).find('.dat') or str(excel_file).find('.txt') ) != -1:
                if str(excel_file).find('.dat') != -1:
                    print("inside dat processing ..")
                    with open('dat.txt', 'wb+') as destination:
                      for chunk in excel_file.chunks():
                         destination.write(chunk)
                    f=open('dat.txt')
                    next(f)
                    for line in f:
                        data=line
                        
                        data=data.split(",")
                        # print(data)
                        # print("dat file procesing")
                        sendData={
                                    "AccountNo": int(data[0].strip()),"AccountType":"","Name":data[2],"PreviousBalance":int(data[3].strip()),
                                    "OpenDate":data[4].replace(".","-"),"Mobile":"","AgentName":agentName,"id":1
                ,
                                }
                        # print("sendData",sendData)
                        headers={'Content-Type':'application/json'}
                        read=requests.post(base_url+'/product-create/',json=sendData,headers=headers) 
                        print("read post=",read)
                if str(excel_file).find('.txt') != -1:
                    print("inside text processing ..")
                    with open('text1.txt', 'wb+') as destination:
                      for chunk in excel_file.chunks():
                         destination.write(chunk)
                    f=open('text1.txt')
                    next(f)
                    for line in f:
                        data=line
                        data=data.split(",")
                        # print("data=",data)
                        # sendData={}
                            # print("Text file proessing ")
                            # print("Acccount No:",data[2].rstrip())
                            # print("Account Type:",data[1])
                            # print("Name:",data[4])
                            # print("Previous Balance:",data[5].strip())
                            # print("Opening Date:",data[6].replace(".","-"))
                            # print("Agentname:",agentName)
                        sendData1={
                                    "AccountNo": data[2],
                                    "AccountType":data[1],
                                    "Name":data[4],
                                    "PreviousBalance":data[5],
                                    "OpenDate":data[6],
                                    "Mobile":"",
                                    "AgentName":agentName,
                                    "id":1
                ,
                                }
                        print("sendData=",sendData1)
                        headers={'Content-Type':'application/json'}
                        read=requests.post(base_url+'/product-create/',json=sendData1,headers=headers) 
                        print("read post=",read)
                
            except Exception  as e:
                # dat_file = request.FILES["dat_file"]
                # print("dat_file=",dat_file)
                check=2
                checkdata={
                    "check":check,
                    "message":"Failed to insert , Please check File type"
                }
                
            global fn
            check=1
            data1={
                    "is_admin":0,
                    "is_login":1,
                    "first_name":fn,
                    "check":check,
                    }
            
            return render(request,'index.html',data1)
        else:
             check=2
             data1={
                    "is_admin":0,
                    "is_login":1,
                    "first_name":fn,
                    "check":check,
                    }

             return render(request,'index.html',data1)
    
def uploadDat(request):
    if "GET" == request.method:
        check=2
        return render(request, 'uploadExcel.html', {})
    else:
        print("We will delete and then upload")
        checkDelete=0
        global agentName
        print("agentName=",agentName)
        try:
            url=base_url+'/del-product/'+agentName
            x = requests.delete(url)
            print('deleted from api product db')
            url=base_url+'/del-downloadexcel/'+agentName
            print('deleted from api downloadexcel db')
            y= requests.delete(url)
            checkDelete=1
        except Exception  as e:
            checkDelete=0
        check=2
        dat_file = request.FILES["dat_file"]
        # fn1=excel_file.split(".")
        print("dat_file",dat_file)
        with open('name.txt', 'wb+') as destination:
            for chunk in dat_file.chunks():
                destination.write(chunk)
        # with open('name.txt', 'r', encoding='utf-8') as f:
        #      lines = f.readlines()
        f=open('name.txt')
        next(f)
        for line in f:
                data=line
                #print(data)
                data=data.split(",")
                # print("Acccount No:",data[0])
                # print("Name:",data[2])
                # print("Previous Balance:",data[3])
                # print("Opening Date:",data[4])
                sendData={
                        "AccountNo": int(data[0].strip()),"AccountType":"","Name":data[2],"PreviousBalance":int(data[3].strip()),
                        "OpenDate":data[4].replace(".","-"),"Mobile":"","AgentName":agentName,"id":1
    ,
                    }
                print(sendData)
                headers={'Content-Type':'application/json'}
                read=requests.post(base_url+'/product-create/',json=sendData,headers=headers) 
                print("read post=",read)

        global fn
        data1={
                    "is_admin":0,
                    "is_login":1,
                    "first_name":fn,
                    "check":check,
                    }
            
        return render(request,'index.html',data1)
def downloadExcel1(request):
    if "GET" == request.method:
        check=2
        return render(request, 'downloadExcel.html', {})
    else:
        
        response = HttpResponse(content_type='application/ms-excel')
        response['Content-Disposition'] = 'attachment; filename="report.xlsx"'

        x = str(datetime.datetime.now())
        dt=x.split(" ")
        print(dt[0])
        time= dt[1].split(".")
        print(time[0])

        Today1 = dt[0]
        Time=time[0]

        import openpyxl
        
        wb = openpyxl.Workbook()
        sheet = wb.active
        read=requests.get(base_url+'/saved-list/').json()
        print("Length of Json data =",len(read))
        c1heading= sheet.cell(row=1,column=1)
        c1heading.value="Date"
        c2heading= sheet.cell(row=1,column=2)
        c2heading.value="AccountNo"
        c3heading= sheet.cell(row=1,column=3)
        c3heading.value="Amount"
        c4heading= sheet.cell(row=1,column=4)
        c4heading.value="Receipt No"
        c5heading= sheet.cell(row=1,column=5)
        c5heading.value="OpenDate"
        j=1
        for i in range(0,len(read)):
            c1 = sheet.cell(row = j+1, column = 1)
            c1.value = Today1
            
            c2 = sheet.cell(row= j+1 , column = 2)
            c2.value = int(read[i]['AccountNo'])

            c3 = sheet.cell(row= j+1 , column = 3)
            c3.value = float(read[i]['Recieved'])
            
            c4 = sheet.cell(row= j+1 , column = 4)
            c4.value = read[i]['id']
            # c4.value =  float("{:.2f}".format(float(read[i]['PresentBalance']))) 
            # c4.value = round(float(read[i]['PresentBalance']))

            # c5= sheet.cell(row= j+1 , column = 5)
            # c5.value= read[i]['OpenDate']
            j=j+1
        wb.save(response)
        
        print(read[0]['Name'])
        return response
        # return render(request, 'downloadExcel.html', {})

def readData(request):
    if "GET" == request.method:
        return render(request, 'readData.html', {})
    else:

        read=requests.get(base_url+'/api/product-list/').json()
        # print(read)
        
        done = json2html.convert(json=read)
        # print(done)
        with open(".//api//templates//dataview.html",'w') as f:
            f.writelines(done)

    return render(request, 'dataview.html')

def index(request):
    return render(request, "index.html")

def index1(request):
    return render(request, "index1.html")
def privatePolicy(request):
    return render(request,"privacypolicy.html")
def login1(request):
    if request.method== 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = auth.authenticate(username=username,password=password)
        print('user',user)
        global agentName
        agentName=username
        print('in Login agent Name',agentName)
        if user is not None:
            auth.login(request, user)
            return redirect("/")
        else:
            messages.info(request,'invalid credentials')
            return redirect('login')

    else:
        return render(request,'login.html')    

def login(request):
    if request.method== 'POST':
        username = request.POST['username']
        password = request.POST['password']

        django_user = auth.authenticate(username=username, password=password)
        if django_user is not None and django_user.is_superuser:
            auth.login(request, django_user)
            data={
                "is_admin":1,
                "is_login":1,
                "first_name":django_user.first_name or django_user.username
            }
            return render(request,'index.html',data)

        try:
            read = agent.objects.get(username=username)
        except agent.DoesNotExist:
            messages.info(request,'invalid credentials')
            data={
                "is_login":0,
                "first_name":""
            }
            return render(request,'login.html',data)

        if password==read.password:
            if read.is_admin==str(1):
                data={
                "is_admin":1,
                "is_login":1,
                "first_name":read.first_name
                }
                print(data)
                
            else:
                data={
                "is_admin":0,
                "is_login":1,
                "first_name":read.first_name
                }
            global agentName
            agentName = read.username
            global fn
            fn=read.first_name
            print("Agent Name in Login",agentName)
            # return redirect("/",data)
            return render(request,'index.html',data)
        else:
            messages.info(request,'invalid credentials')
            data={
                "is_login":0,
                "first_name":""
            }
            return render(request,'login.html',data)

    else:
        return render(request,'login.html')    

def register(request):

    if request.method == 'POST':
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        username = request.POST['username']
        password1 = request.POST['password1']
        password2 = request.POST['password2']
        email = request.POST['email']
        mobile =  request.POST['mobile']
        if password1==password2:
            # if User.objects.filter(username=username).exists():
            #     messages.info(request,'Username already registered')
            #     return redirect('register')
            # elif User.objects.filter(email=email).exists():
            #     messages.info(request,'Email already registered')
            #     return redirect('register')
            # else:   
            #     user = User.objects.create_user(username=username, password=password1, email=email,first_name=first_name,last_name=last_name)
            #     user.save();
            data={  "first_name":first_name,
                    "last_name": last_name,
                    "username":username,
                     "email":email,
                    "mobile":mobile,
                    "password":password1,
                }
            print("data=",data)
            headers={'Content-Type':'application/json'}
            read=requests.post(base_url+'/save-mobile/',json=data,headers=headers)
            print(read)
            print('user created')
            return redirect('login')
            # global fn
            # data1={
            #         "first_name":fn,
            #         "is_login":1
            # }
            # return render(request,'login.html')

        else:
            messages.info(request,'password not matching..')    
            return redirect('register')
        return redirect('/')
        
    else:
        return render(request,'register.html')



def logout(request):
    auth.logout(request)
    return redirect('/')    

def saveform(request):
    return render(request,'saveRecieved.html')


# def saverecieved1(request):
#      if request.method == 'POST':
#         x = str(datetime.datetime.now())
#         dt=x.split(" ")
#         print(dt[0])
#         time= dt[1].split(".")
#         print(time[0])

#         Today = dt[0]
#         Time=time[0]
#         data={}
#         AccountNo = request.POST['AccountNo']
#         print("================ After searching Account =============\n")
#         readSave=requests.get(base_url+'/saved-detail/'+int(AccountNo)).json()
#         print ("got details=",readSave)
#         if readSave=="Account doesnt exist in database" or readSave==[]:
#             print("================ Getting from upload Excel  =============\n")
#             read=requests.get(base_url+'/product-detail/'+int(AccountNo)).json()
#             print('read=',read)
#             data={
#                 "AccountNo": int(read['AccountNo']),"AccountType":read['AccountType'],"Name":read['Name'],
#                 "PreviousBalance":float(read['PreviousBalance']),
#                         "OpenDate":read['OpenDate'],"Mobile":read['Mobile'],"AgentName":read['AgentName'],
#             }
#         else:
#             # print('readSave[AccountNo]=',readSave[-1]['PresentBalance'])
#             print("================ Getting from Saved Table  =============\n")
#             read=readSave
            
#             data={
#                 "AccountNo": int(read[-1]['AccountNo']),"AccountType":read[-1]['AccountType'],"Name":read[-1]['Name'],
#                 "PreviousBalance":float(read[-1]['PresentBalance']),
#                         "OpenDate":read['OpenDate'],"Mobile":read[-1]['Mobile'],"AgentName":read[-1]['AgentName'],
#             }
           
#         print('data=',data)    
#         # headers={'Content-Type':'application/json'}
#         # getPostResult=requests.post(base_url+'/save-insert/',json=data,headers=headers)
#         # print("getPostResult=",getPostResult)
#      return render(request,'saveRecieved.html',data)

def saverecieved1(request):
     if request.method == 'POST':
        x = str(datetime.datetime.now())
        dt=x.split(" ")
        print(dt[0])
        time= dt[1].split(".")
        print(time[0])
        global agentName;
        Today = dt[0]
        Time=time[0]
        data={}
        AccountNo = request.POST['AccountNo']
        print("================ After searching Account =============\n")
        readSave=requests.get(base_url+'/saved-detail/'+(AccountNo)).json()
        print ("got details=",readSave)
        if readSave=="Account doesnt exist in database" or readSave==[]:
            print("================ Getting from upload Excel  =============\n")
            read=requests.get(base_url+'/product-detail/'+(AccountNo)).json()
            print('len of read=',len(read))
            for i in range(0,len(read)):
                if(agentName==read[i]['AgentName']):
                    found=i;
                    break;
            # data={
            #     "AccountNo": int(read['AccountNo']),"AccountType":read['AccountType'],"Name":read['Name'],
            #     "PreviousBalance":float(read['PreviousBalance']),
            #             "OpenDate":read['OpenDate'],"Mobile":read['Mobile'],"AgentName":read['AgentName'],
            # }
            data={
                "AccountNo": int(read[found]['AccountNo']),"AccountType":read[found]['AccountType'],"Name":read[found]['Name'],
                "PreviousBalance":float(read[found]['PreviousBalance']),
                        "OpenDate":read[found]['OpenDate'],"Mobile":read[found]['Mobile'],"AgentName":read[found]['AgentName'],
            }
            print('actype=',read[found]['AccountType'])
        else:
            # print('readSave[AccountNo]=',readSave[-1]['PresentBalance'])
            print("================ Getting from Saved Table  =============\n")
            read=readSave
            
            data={
                "AccountNo": int(read[-1]['AccountNo']),"AccountType":read[-1]['AccountType'],"Name":read[-1]['Name'],
                "PreviousBalance":float(read[-1]['PresentBalance']),
                        "OpenDate":read[-1]['OpenDate'],"Mobile":read[-1]['Mobile'],"AgentName":read[-1]['AgentName'],
            }
           
        print('data=',data)    
        # headers={'Content-Type':'application/json'}
        # getPostResult=requests.post(base_url+'/save-insert/',json=data,headers=headers)
        # print("getPostResult=",getPostResult)
     return render(request,'saveRecieved.html',data)

def saveReport12(request):
     if request.method == 'POST':
        readSave=requests.get(base_url+'/unique-ac-list/').json()
        if(len(readSave)>0):
            for i in range(0,len(readSave)):
                    AccountNo = readSave[i]['AccountNo']
                    deleteReport = requests.get(base_url+'/report-delete/'+(AccountNo)).json()
                    print("del status=",deleteReport)
        

        data={}
        print('length of readSave=',len(readSave))
        if( len(readSave)>0):
            total=[]
            for i in range(0,len(readSave)):
                AccountNo = readSave[i]['AccountNo']
                read = requests.get(base_url+'/saved-detail/'+(AccountNo)).json()
                print('length of read=',len(read))
                sum=0
                
                for i in range(0,len(read)):
                    sum=float(sum)+float(read[i]['Recieved'])
                total.append(sum)
                print('Total Recieved=',sum)
            print('Total length of  List =',len(total))
        # print('REport AccountNo=',len(readSave))
        if( len(readSave)>0):
            for i in range(0,len(readSave)):
                AccountNo = readSave[i]['AccountNo']
                read = requests.get(base_url+'/saved-detail/'+(AccountNo)).json()
                
                # print('read=',read[-1])
                data={
                    "AccountNo": read[-1]['AccountNo'],"AccountType":read[-1]['AccountType'],"Name":read[-1]['Name'],
                    "Recieved":total[i],
                            "OpenDate":read[-1]['OpenDate'],"Mobile":read[-1]['Mobile'],"AgentName":read[-1]['AgentName'],
                }
                # print('data=',data)
                headers={'Content-Type':'application/json'}
                getPostResult=requests.post(base_url+'/report-insert/',json=data,headers=headers)
                # print("getPostResult=",getPostResult)
            response = HttpResponse(content_type='application/ms-excel')
            response['Content-Disposition'] = 'attachment; filename="report.xlsx"'

            import openpyxl
            
            wb = openpyxl.Workbook()
            sheet = wb.active
            read=requests.get(base_url+'/report-list/').json()
            print("Length of Json data =",len(read))
            c1heading= sheet.cell(row=1,column=1)
            c1heading.value="Date"
            c2heading= sheet.cell(row=1,column=2)
            c2heading.value="AccountNo"
            c3heading= sheet.cell(row=1,column=3)
            c3heading.value="Amount"
            c4heading= sheet.cell(row=1,column=4)
            c4heading.value="RecieptNo"
           
            j=1
            for i in range(0,len(read)):
                c1 = sheet.cell(row = j+1, column = 1)
                c1.value = "2022-08-25"
                
                c2 = sheet.cell(row= j+1 , column = 2)
                c2.value = int(read[i]['AccountNo'])

                c3 = sheet.cell(row= j+1 , column = 3)
                c3.value = float(read[i]['Recieved'])
                
                c4 = sheet.cell(row= j+1 , column = 4)
                c4.value = read[i]['id']
               
                j=j+1
            wb.save(response)
            
            return response
        else:
            return Response("No Data")


def saveReport1(request):
     if request.method == 'POST':
        filetypes = request.POST['filetypes']
        print('filetypes=',filetypes);
        if(filetypes=='1'):
            global agentName
            print("inside the download report agentName= ",agentName)       
            x = str(datetime.datetime.now())
            dt=x.split(" ")
            print(dt[0])
            time= dt[1].split(".")
            print(time[0])
            d= datetime.datetime.today()
            Today = d.strftime("%d-%m-%Y") 

            Time=time[0]
            read = requests.get(base_url+'/saved-detail-user/'+(agentName)).json()
            print('length of read=',len(read))
            data={
                        "AccountNo": read[-1]['AccountNo'],"AccountType":read[-1]['AccountType'],"Name":read[-1]['Name'],
                        "Recieved":read[-1]['Recieved'],
                                "OpenDate":read[-1]['OpenDate'],"Mobile":read[-1]['Mobile'],"AgentName":read[-1]['AgentName'],
                    }
                
            response = HttpResponse(content_type='application/ms-excel')
            response['Content-Disposition'] = 'attachment; filename="report.xlsx"'

                
            import openpyxl
            wb = openpyxl.Workbook()
            sheet = wb.active
            # read=requests.get(base_url+'/report-list/').json()
            print("Length of Json data =",len(read))
            c1heading= sheet.cell(row=1,column=1)
            c1heading.value="Date"
            c2heading= sheet.cell(row=1,column=2)
            c2heading.value="AccountNo"
            c3heading= sheet.cell(row=1,column=3)
            c3heading.value="Amount"
            c4heading= sheet.cell(row=1,column=4)
            c4heading.value="RecieptNo"
            
            j=1
            for i in range(0,len(read)):
                    c1 = sheet.cell(row = j+1, column = 1)
                    c1.value = Today
                    
                    c2 = sheet.cell(row= j+1 , column = 2)
                    c2.value = int(read[i]['AccountNo'])

                    c3 = sheet.cell(row= j+1 , column = 3)
                    c3.value = float(read[i]['Recieved'])
                    
                    c4 = sheet.cell(row= j+1 , column = 4)
                    c4.value = read[i]['id']
                
                    j=j+1
            wb.save(response)
                
            return response
        if(filetypes=='2'):
            print("Its a text doc")
            first_column='   N+'
            second_column = 'PIGMI'
            fourth_column='         0'
            eighth_column='         0@'
            read = requests.get(base_url+'/saved-detail-user/'+(agentName)).json()
            print('length of read=',len(read))

            with open('Text.txt', 'w+') as destination:
                for i in range(0,len(read)):
                    if(len(read[i]['AccountNo'])==5):
                        third_column=read[i]['AccountNo']+'              '
                    if(len(read[i]['AccountNo'])==4):
                        third_column=read[i]['AccountNo']+'               '
                    fifth_column=read[i]['Name']
                    if(len(fifth_column)>=20):            
                        fifth_column=read[i]['Name'][0:20]
                    else:
                        length=20-len(fifth_column)
                        spaces=''
                        for j in range(0,length):
                            spaces=spaces+' '
                        fifth_column=read[i]['Name']+spaces

                    sixth_column=read[i]['PresentBalance']
                    length=10-len(sixth_column)
                    spaces=''
                    for j in range(0,length):
                        spaces=spaces+' '
                    sixth_column=spaces+read[i]['PresentBalance']
                    seventh_column=read[i]['OpenDate'].split(" ")
                    full_str=first_column+','+second_column+','+third_column+','+fourth_column+','+fifth_column+','+sixth_column+','+seventh_column[0]+','+eighth_column
                    destination.write(str(full_str)+'\n')
            f=open('Text.txt')
            file_data = f.read()
            response = HttpResponse(file_data, content_type='application/text charset=utf-8')
            response['Content-Disposition'] = 'attachment; filename="PCRX.txt"'
            return response
        if(filetypes=='3'):
            print("Its a Dat doc")
            first_column=''
            second_column = '0     '
            third_column=''
            fourth_column=''
            fifth_column=''
            sixth_column='0     '
            read = requests.get(base_url+'/saved-detail-user/'+(agentName)).json()
            print('length of read=',len(read))

            with open('Text.dat', 'w+') as destination:
                for i in range(0,len(read)):
                    if(len(read[i]['AccountNo'])==5):
                        first_column=' '+read[i]['AccountNo']
                    if(len(read[i]['AccountNo'])==4):
                        first_column='  '+read[i]['AccountNo']

                    third_column=read[i]['Name']
                    if(len(third_column)>=16):            
                        third_column=read[i]['Name'][0:16]
                    else:
                        length=16-len(third_column)
                        spaces=''
                        for j in range(0,length):
                            spaces=spaces+' '
                        third_column=read[i]['Name']+spaces

                    fourth=read[i]['PresentBalance'].split(".")
                    print('fouth=',fourth)
                    fourth_column=fourth[0]
                    length=6-len(fourth_column)
                    spaces=''
                    for j in range(0,length):
                        spaces=spaces+' '
                    fourth_column=spaces+fourth_column
                    fifth_column=read[i]['OpenDate'].split(" ")
                    full_str=first_column+','+second_column+','+third_column+','+fourth_column+','+fifth_column[0]+','+sixth_column
                    destination.write(str(full_str)+'\n')
            f=open('Text.dat')
            file_data = f.read()
            response = HttpResponse(file_data, content_type='application/dat charset=utf-8')
            response['Content-Disposition'] = 'attachment; filename="PCRX.dat"'
            return response
       


from django.contrib.auth.hashers import check_password
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import csrf_exempt, ensure_csrf_cookie


def admindashboard(request):

    # ---- CHECK IF ADMIN IS LOGGED IN ----
    if 'admin_username' not in request.session:
        return redirect('adminlogin')

    # ---- FETCH ADMIN DATA USING SESSION USERNAME ----    
    username = request.session['admin_username']    
    admin_data = admindata.objects.get(username=username)

    
    context = {
        'admin_data': admin_data,
        'total_agents': agent.objects.count(),
        'total_banks': agent.objects.values('bank').distinct().count(),
    }
    return render(request, 'admindashboard.html', context)


@never_cache
@ensure_csrf_cookie
def adminlogin(request):
    if request.method == 'POST':        
        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            admin_data = admindata.objects.get(username=username)
        except admindata.DoesNotExist:
            messages.error(request, "Invalid username or password")
            return render(request, 'adminlogin.html')

        # Validate hashed password
        if check_password(password, admin_data.password):
            request.session['admin_username'] = admin_data.username            
            return redirect('admindashboard')
        else:
            messages.error(request, "Invalid username or password")
            return render(request, 'adminlogin.html')


    return render(request, 'adminlogin.html')



def adminlogout(request):
    # Remove only admin session
    if 'admin_username' in request.session:
        del request.session['admin_username']

    return redirect('adminlogin')

from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.db.models import Count
from .models import agent, admindata

from datetime import datetime
from dateutil.relativedelta import relativedelta

from datetime import datetime
from dateutil.relativedelta import relativedelta
from django.shortcuts import render, redirect
from django.contrib import messages
from django.db.models import Count, OuterRef, Subquery
from .models import agent, SubscriptionHistory, admindata


# =========================
# AGENTS LIST VIEW
# =========================
def agents(request):
    if 'admin_username' not in request.session:
        return redirect('adminlogin')

    username = request.session['admin_username']
    admin_data = admindata.objects.get(username=username)

    # 🔥 Latest subscription per agent
    latest_sub = SubscriptionHistory.objects.filter(
        agent=OuterRef('pk')
    ).order_by('-created_at')

    agents_data = agent.objects.annotate(
        last_subscription_date=Subquery(
            latest_sub.values('subscription_date')[:1]
        ),
        last_subscription_period=Subquery(
            latest_sub.values('subscription_period')[:1]
        ),
        last_license_end_date=Subquery(
            latest_sub.values('license_end_date')[:1]
        ),
    )

    total_agents = agent.objects.count()
    total_banks = agent.objects.values("bank").distinct().count()
    bank_groups = agent.objects.values("bank").annotate(total=Count("bank"))

    context = {
        "admin_data": admin_data,
        "agents_data": agents_data,
        "total_agents": total_agents,
        "total_banks": total_banks,
        "bank_groups": bank_groups,
    }

    return render(request, 'agents.html', context)

# =========================
# AGENT DETAILS VIEW
# =========================
def agent_details(request, agent_id):
    if 'admin_username' not in request.session:
        return redirect('adminlogin')

    try:
        agent_data = agent.objects.get(id=agent_id)
    except agent.DoesNotExist:
        messages.error(request, 'Agent not found')
        return redirect('agents')

    # 🔥 Subscription history (latest first)
    subscription_history = SubscriptionHistory.objects.filter(
        agent=agent_data
    ).order_by('-created_at')

    # 🔥 CURRENT subscription = latest record
    current_subscription = subscription_history.first()

    context = {
        'admin_data': admindata.objects.get(username=request.session['admin_username']),
        'agent': agent_data,
        'subscription_history': subscription_history,
        'current_subscription': current_subscription,
    }

    return render(request, 'agentdata.html', context)


# top of views.py
from datetime import datetime, date
from dateutil.relativedelta import relativedelta   # pip install python-dateutil
import traceback
from django.shortcuts import redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password
from django.db import IntegrityError, transaction

def _agent_duplicate_error(username, email, mobile, exclude_id=None):
    agents = agent.objects.all()
    if exclude_id is not None:
        agents = agents.exclude(pk=exclude_id)
    if agents.filter(username__iexact=username).exists():
        return "Username already exists. Please use a different username."
    if agents.filter(email__iexact=email).exists():
        return "Email already exists. Please use a different email address."
    if agents.filter(mobile=mobile).exists():
        return "Mobile number already exists. Please use a different mobile number."
    return None

def validate_agent_unique(request):
    if 'admin_username' not in request.session:
        return JsonResponse({"available": False, "message": "Your admin session has expired."}, status=401)

    field = request.GET.get("field", "").strip()
    value = request.GET.get("value", "").strip()
    exclude_id = request.GET.get("exclude_id", "").strip()

    field_config = {
        "username": ("username__iexact", "Username"),
        "email": ("email__iexact", "Email address"),
        "mobile": ("mobile", "Mobile number"),
    }
    if field not in field_config:
        return JsonResponse({"available": False, "message": "Invalid field."}, status=400)
    if not value:
        return JsonResponse({"available": False, "message": f"{field_config[field][1]} is required."})

    agents = agent.objects.all()
    if exclude_id.isdigit():
        agents = agents.exclude(pk=int(exclude_id))

    lookup, label = field_config[field]
    exists = agents.filter(**{lookup: value}).exists()
    return JsonResponse({
        "available": not exists,
        "message": f"{label} is already used by another agent." if exists else f"{label} is available.",
    })

def parse_indian_date(value):
    value = (value or "").strip()
    for fmt in ("%d/%m/%Y", "%d-%m-%Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            continue
    try:
        return datetime.fromisoformat(value)
    except Exception:
        raise ValueError(f"date_joined value '{value}' is in an unrecognized format")

# CREATE AGENT
def create_agent(request):
    if 'admin_username' not in request.session:
        return redirect('adminlogin')

    if request.method != "POST":
        return redirect('agents')

    try:
        first_name = request.POST.get("first_name", "").strip()
        last_name = request.POST.get("last_name", "").strip()
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        mobile = request.POST.get("mobile", "").strip()
        password = request.POST.get("password", "").strip()
        date_joined_str = request.POST.get("date_joined", "").strip()
        bank = request.POST.get("bank", "").strip()
        agentPrinterCode = request.POST.get("agentPrinterCode", "").strip()
        subscription_period = request.POST.get("subscription_period", "").strip()

        duplicate_error = _agent_duplicate_error(username, email, mobile)
        if duplicate_error:
            messages.error(request, duplicate_error)
            return redirect('agents')

        if not date_joined_str:
            raise ValueError("date_joined is required and must be a valid date")

        date_obj = parse_indian_date(date_joined_str)
        date_joined = date_obj.strftime("%d/%m/%Y")

        # Calculate license_end_date (datetime object)
        years = 0
        if subscription_period:
            try:
                years = int(subscription_period.split()[0])
            except Exception:
                years = 0

        license_end_dt = date_obj + relativedelta(years=years)
        license_end_date = license_end_dt.strftime("%d-%m-%Y")

        # Create object safely by assigning fields and translating dates to proper types
        a = agent()  # your model class (you used lowercase 'agent' in existing code)
        a.first_name = first_name
        a.last_name = last_name
        a.username = username
        a.email = email
        a.mobile = mobile
        a.password = password

        a.date_joined = date_joined

        a.bank = bank
        a.agentPrinterCode = agentPrinterCode
        a.subscription_date=date_joined
        a.subscription_period = subscription_period

        a.license_end_date = license_end_date

        try:
            with transaction.atomic():
                a.save()
                SubscriptionHistory.objects.create(
                    agent=a,
                    subscription_date=date_joined,
                    subscription_period=subscription_period,
                    license_end_date=license_end_date
                )
        except IntegrityError:
            messages.error(request, "Username, email, and mobile number must each be unique.")
            return redirect('agents')

        messages.success(request, "Agent created successfully.")
        return redirect('agents')

    except Exception as e:
        print("Error creating agent:", str(e))
        traceback.print_exc()
        messages.error(request, f"Failed to create agent: {str(e)}")
        return redirect('agents')


# at top of views.py
from datetime import datetime, date
from dateutil.relativedelta import relativedelta   # pip install python-dateutil
import traceback
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404

# ----- view -----
def update_agent(request, agent_id):
    print("in update action")
    if 'admin_username' not in request.session:
        return redirect('adminlogin')

    # Use get_object_or_404 for safety
    a = get_object_or_404(agent, id=agent_id)  
    print("in update action before post")

    if request.method == "POST":
        print("in update action inside post")
        try:
            # Read POST values into local vars first
            first_name = request.POST.get("first_name", "").strip()
            last_name = request.POST.get("last_name", "").strip()
            username = request.POST.get("username", "").strip()
            email = request.POST.get("email", "").strip()
            mobile = request.POST.get("mobile", "").strip()
            password = request.POST.get("password")
            date_joined_str = request.POST.get("date_joined")
            bank = request.POST.get("bank")
            agentPrinterCode = request.POST.get("agentPrinterCode")
            subscription_period = request.POST.get("subscription_period")

            duplicate_error = _agent_duplicate_error(username, email, mobile, exclude_id=a.pk)
            if duplicate_error:
                messages.error(request, duplicate_error)
                return redirect('agents')

            # assign basic fields
            a.first_name = first_name
            a.last_name = last_name
            a.username = username
            a.email = email
            a.mobile = mobile
            a.password = password   # NOTE: storing plaintext passwords is insecure (see notes below)
            a.bank = bank
            a.agentPrinterCode = agentPrinterCode
            if date_joined_str:
                a.date_joined = parse_indian_date(date_joined_str).strftime("%d/%m/%Y")
            # a.subscription_period = subscription_period

            # # Parse date_joined from the POST string using multiple common formats
            # date_obj = None
            # if date_joined_str:
            #     for fmt in ("%d-%m-%Y", "%Y-%m-%d", "%d/%m/%Y"):
            #         try:
            #             date_obj = datetime.strptime(date_joined_str, fmt)
            #             break
            #         except ValueError:
            #             continue
            #     if date_obj is None:
            #         # try to handle if client sent an ISO date/time fragment
            #         try:
            #             date_obj = datetime.fromisoformat(date_joined_str)
            #         except Exception:
            #             raise ValueError(f"date_joined value '{date_joined_str}' is in an unrecognized format")

            #     # If your model field is DateField, store date(); if DateTimeField, store the datetime
            #     if hasattr(a, 'date_joined') and (isinstance(a.date_joined, date) or a._meta.get_field('date_joined').get_internal_type() in ['DateField']):
            #         a.date_joined = date_obj.date()
            #     else:
            #         a.date_joined = date_obj

            # # Calculate license_end_date safely
            # years = 0
            # if subscription_period:
            #     # expected like "1 Year" or "2 Year(s)" — extract leading integer
            #     try:
            #         years = int(subscription_period.split()[0])
            #     except Exception:
            #         years = 0

            # # If we have a date_obj, compute end date; otherwise use existing a.date_joined if present
            # base_dt = date_obj or (datetime.combine(a.date_joined, datetime.min.time()) if isinstance(a.date_joined, date) else None)
            # if base_dt:
            #     license_end_dt = base_dt + relativedelta(years=years)
            #     # store as date if model expects DateField
            #     try:
            #         if a._meta.get_field('license_end_date').get_internal_type() == 'DateField':
            #             a.license_end_date = license_end_dt.date()
            #         else:
            #             a.license_end_date = license_end_dt
            #     except Exception:
            #         # fallback to string if model field is CharField (not ideal)
            #         a.license_end_date = license_end_dt.strftime("%d-%m-%Y")
            # else:
            #     # If no base date, clear or leave unchanged — here we leave unchanged
            #     pass

            try:
                with transaction.atomic():
                    a.save()
            except IntegrityError:
                messages.error(request, "Username, email, and mobile number must each be unique.")
                return redirect('agents')
            messages.success(request, "Agent updated successfully.")
            return redirect('agents')

        except Exception as e:
            # Print stacktrace in server log and show a friendly error message
            print("Error updating agent:", str(e))
            traceback.print_exc()
            messages.error(request, f"Failed to update agent: {str(e)}")
            # redirect back to agents list or re-render the form with existing context
            return redirect('agents')

    context = {"agent": a}
    return render(request, "update_agent.html", context)


from datetime import datetime
from dateutil.relativedelta import relativedelta
from django.shortcuts import redirect
from django.contrib import messages
from .models import agent, SubscriptionHistory


def update_subscription(request, agent_id):

    # 🔐 Auth check
    if 'admin_username' not in request.session:
        return redirect('adminlogin')

    # 🎯 Fetch agent (fail fast if not found)
    try:
        ag = agent.objects.get(id=agent_id)
    except agent.DoesNotExist:
        messages.error(request, "Agent not found.")
        return redirect('agents')

    if request.method != "POST":
        return redirect('agents')

    # 📥 Read form input
    subscription_period = request.POST.get("subscription_period")

    if not subscription_period:
        messages.error(request, "Subscription period is required.")
        return redirect('agents')

    today = datetime.now()

    # 🧠 Safely parse existing license_end_date
    if ag.license_end_date:
        try:
            # format: DD-MM-YYYY
            agent_end_date = datetime.strptime(ag.license_end_date, "%d-%m-%Y")
        except ValueError:
            # format: YYYY-MM-DD HH:MM:SS
            agent_end_date = datetime.strptime(
                str(ag.license_end_date).split(" ")[0],
                "%Y-%m-%d"
            )
    else:
        agent_end_date = today

    # ▶ Decide subscription start date
    subscription_start_date = (
        agent_end_date if agent_end_date > today else today
    )

    # 📆 Extract years (e.g. "2 Year")
    try:
        years = int(subscription_period.split()[0])
    except (ValueError, IndexError):
        messages.error(request, "Invalid subscription period format.")
        return redirect('agents')

    # 📅 Calculate new license end date
    new_end_date = subscription_start_date + relativedelta(years=years)

    # 📝 Store dates as strings (current DB design)
    subscription_date_str = subscription_start_date.strftime("%d-%m-%Y")
    license_end_date_str = new_end_date.strftime("%d-%m-%Y")

    # 💾 Save subscription history
    SubscriptionHistory.objects.create(
        agent=ag,
        subscription_date=subscription_date_str,
        subscription_period=subscription_period,
        license_end_date=license_end_date_str
    )

    # 🔄 Update agent's license_end_date
    ag.license_end_date = license_end_date_str
    ag.save(update_fields=["license_end_date"])

    messages.success(request, "Subscription updated successfully.")
    return redirect('agents')



# DELETE AGENT (keep as is)
def delete_agent(request, agent_id):
    if 'admin_username' not in request.session:
        return redirect('adminlogin')

    agent_obj = agent.objects.get(id=agent_id)  
    agent_obj.delete()
    messages.success(request, "Agent deleted successfully.")
    return redirect('agents')

from datetime import datetime

from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Product, downloadexcel
from .serializers import ProductSerializer, DownloadExcelSerializer


@method_decorator(csrf_exempt, name="dispatch")
class ProductCreate(APIView):

    def post(self, request):
        try:
            agent_name = request.data.get("AgentName")
            if not agent_name:
                return Response(
                    {"error": "AgentName is required"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            # find last product for that agent
            last_product = Product.objects.filter(AgentName=agent_name).order_by('-id').first()

            if not last_product:
                return Response(
                    {"error": "No previous records found for this agent"},
                    status=status.HTTP_404_NOT_FOUND
                )

            # Generate new values
            try:
                new_account_no = int(last_product.AccountNo) + 1
            except (TypeError, ValueError):
                return Response(
                    {"error": "Last product AccountNo is not a valid integer"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            new_account_type = last_product.AccountType
            today_str = datetime.now().strftime("%d-%m-%Y")

            updated_data = request.data.copy()
            updated_data["AccountNo"] = new_account_no
            updated_data["AccountType"] = new_account_type
            updated_data["OpenDate"] = today_str

            # Save Product
            serializer = ProductSerializer(data=updated_data)
            if not serializer.is_valid():
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

            product = serializer.save()

            current_time_str = datetime.now().strftime("%H:%M:%S")
            received_amount = request.data.get("Recieved", 0)

            download_data = {
                "AccountNo": product.AccountNo,
                "AccountType": product.AccountType,
                "Name": product.Name,
                "PreviousBalance": 0,
                "OpenDate": product.OpenDate,
                "Mobile": product.Mobile,
                "AgentName": product.AgentName,
                "PresentBalance": received_amount,
                "Today": today_str,
                "Time": current_time_str,
                "Recieved": received_amount,
            }

            down_serializer = DownloadExcelSerializer(data=download_data)
            if not down_serializer.is_valid():
                # optional rollback:
                # product.delete()
                return Response(
                    {
                        "product_created": serializer.data,
                        "download_excel_error": down_serializer.errors
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

            down_serializer.save()

            return Response(
                {
                    "product": serializer.data,
                    "downloadexcel": down_serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


@method_decorator(csrf_exempt, name="dispatch")
class DownloadExcelZeroBalance(APIView):

    def get(self, request):
        try:
            records = downloadexcel.objects.filter(PreviousBalance=0)
            serializer = DownloadExcelSerializer(records, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


from .serializers import AccountSerializer
@method_decorator(csrf_exempt, name="dispatch")
class LatestAccountAPIView(APIView):
    def get(self, request, agent_name):
        response_data = []

        products = Product.objects.filter(AgentName=agent_name)

        for product in products:
            latest_download = (
                downloadexcel.objects
                .filter(AccountNo=product.AccountNo, AgentName=agent_name)
                .order_by('-id')
                .first()
            )

            if latest_download:
                data = {
                    "AccountNo": latest_download.AccountNo,
                    "AccountType": latest_download.AccountType,
                    "Name": latest_download.Name,
                    "PreviousBalance": latest_download.PreviousBalance,
                    "OpenDate": latest_download.OpenDate,
                    "Mobile": latest_download.Mobile,
                    "AgentName": latest_download.AgentName,
                    "PresentBalance": latest_download.PresentBalance,
                    "Today": latest_download.Today,
                    "Time": latest_download.Time,
                    "Recieved": latest_download.Recieved,
                    "source": "downloadexcel",
                }
            else:
                data = {
                    "AccountNo": product.AccountNo,
                    "AccountType": product.AccountType,
                    "Name": product.Name,
                    "PreviousBalance": product.PreviousBalance,
                    "OpenDate": product.OpenDate,
                    "Mobile": product.Mobile,
                    "AgentName": product.AgentName,
                    "source": "product",
                }

            response_data.append(data)

        return Response(response_data, status=status.HTTP_200_OK)


        


