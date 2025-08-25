from django.shortcuts import render ,redirect,HttpResponse
from django.urls import reverse
from django.db.models import Q

from urllib.parse import urlencode
# from.models import student,Query
from.models import *

# Create your views here.
def landing(req):
    return render(req,'landing.html')

def register(req):
    if req.method =='POST':
        n=req.POST.get('name')
        e=req.POST.get('email')
        d=req.FILES.get('document')
        p=req.POST.get('passw')
        cp=req.POST.get('c_passw')
        data = render(req,'login.html')
        data.set_cookie('name',n,max_age=60*60,secure=True)
        data.set_cookie('email',e,max_age=60*60)
        data.set_cookie('document',d)
        data.set_cookie('password',p)
        return data
    return render(req,'landing.html',{'register':'register'})
def login(req):
   if req.method=='POST':
       e=req.POST.get('email',)
       p=req.POST.get('passw')
       e1 = req.COOKIES.get('email')
       p1 = req.COOKIES.get('password')
       if e == e1:
           if p == p1:
               n1 = req.COOKIES['name']
               d1 = req.COOKIES.get('document',"not saved")
               data1= {
                   'name':n1,
                   'email':e1,
                   'document':d1,
                   'password':p1
               }
               return render(req,'userdashboard.html',{'data':data1})
           else:
               msg = "Email and password not match......."
               return render(req,'login.html',{'msg':msg})
       else:
           msg = "Email not saved in cookie"
           return render(req,'register.html',{'msg':msg})
   return render('req','login.html')
   
   
# def dashboard(req, pk):
#     user = student.objects.get(id=pk)
#     data = {
#         'id': user.id,
#         'name': user.name,
#         'email': user.email,
#         'document': user.document,
#         'passw': user.passw
#     }
#     return render(req, 'userdashboard.html', {'data': data})


def dashboard(req ):
    user = student.objects.get(id=req.session['id'])
    data = {
        'id': user.id,
        'name': user.name,
        'email': user.email,
        'document': user.document,
        'passw': user.passw
    }
    return render(req, 'userdashboard.html', {'data': data})



def query(req):
    uid = req.session.get('id')
    user = student.objects.get(id=uid)
    
    data = {
        'id': user.id,
        'name': user.name,
        'email': user.email,
        'document': user.document,
        'passw': user.passw
    }
    return render(req, 'userdashboard.html', {'data': data, 'query': 'query'})




def querydata(req):
    if req.method =='POST':
        n=req.POST.get('name')
        e=req.POST.get('email')
        q=req.POST.get('query')
        
        
        Query.objects.create(name=n,email=e,query=q)
        user=student.objects.get(email=e)
        data={ 'id': user.id,'name':user.name,'email':user.email ,'document':user.document,'passw':user.passw}
        return render(req,'userdashboard.html',{'data':data})

def showquery(req):
    id = req.session.get('id')
    user = student.objects.get(id=id)
    all_query = Query.objects.filter(email=user.email)
    data = {
        'id': user.id,
        'name': user.name,
        'email': user.email,
        'document': user.document,
        'passw': user.passw
    }
    return render(req, 'userdashboard.html', {'data': data, 'all_query': all_query})




def edit(request):
    if request.method == 'POST':
        query_id = request.POST.get('query_id')
        request.session['query_id'] = query_id  
        user = student.objects.get(email=request.session['email'])  

        olddata = Query.objects.get(id=query_id)
        data = {
            'name': user.name,
            'email': user.email,
            'document': user.document,
        }

        return render(request, 'userdashboard.html', {'data': data, 'olddata': olddata})

def edit(request):
    if request.method == 'POST':
        query_id = request.POST.get('query_id')
        request.session['query_id'] = query_id  

        user_id = request.session.get('id')  

        if not user_id:
            pass

        user = student.objects.get(id=user_id)
        olddata = Query.objects.get(id=query_id)

        data = {
            'name': user.name,
            'email': user.email,
            'document': user.document,
        }

        return render(request, 'userdashboard.html', {'data': data, 'olddata': olddata})
from django.shortcuts import render, redirect
from .models import student, Query

def updat(request):
    if request.method == 'POST':
        query_id = request.session.get('query_id')  
        user_id = request.session.get('id')         

        if not query_id or not user_id:
            return HttpResponse("Session expired or invalid access.")

        user = student.objects.get(id=user_id)
        query = Query.objects.get(id=query_id)

        new_query_text = request.POST.get('query')

        if new_query_text:
            query.query = new_query_text
            query.save()

        
        del request.session['query_id']

       
        all_query = Query.objects.filter(email=user.email)
        data = {
            'name': user.name,
            'email': user.email,
            'document': user.document
        }

        return render(request, 'userdashboard.html', {'data': data, 'all_query': all_query})


def delete(request):
    if request.method == 'POST':
        query_id = request.POST.get('query_id')
        Query.objects.get(id=query_id).delete()
        return redirect('showquery')
    else:
        return redirect('showquery')


def search(request):
    if request.method == 'POST':
        sr=request.POST.get('search')
        
        user_id = request.session.get('id')   

        user = student.objects.get(id=user_id)
        data = {
            'name': user.name, 
            'email': user.email,
            'document': user.document,
        }
        all_query = Query.objects.filter(Q(query=sr )|Q( email =sr)| Q(name=sr) )
        return render(request, 'userdashboard.html', {'data': data, 'all_query': all_query})


def logout(request):
    request.session.flush()
    return redirect('landing')