from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def check_number(request):
    cards = [
        {'name': 'Prime Number', 'image': 'images/Prime.png', 'url': 'prime' },
        {'name': 'Armstrong Number', 'image': 'images/Armstrong.png', 'url': 'Armstrong_no'},
        {'name': 'Disarum Number', 'image': 'images/Disarum.png', 'url': 'Disarum'},
        {'name': 'Neon Number', 'image': 'images/Neon.png', 'url': 'Neon'},
        {'name': 'Spy Number', 'image': 'images/Spy.png', 'url': 'Spy'},
        {'name': 'Perfect Number', 'image': 'images/Perfect.png', 'url': 'Perfect'},
        {'name': 'Emirp Number', 'image': 'images/Emirp.png', 'url': 'Emirp'},
        {'name':'Palyprime','image':'images/Palyprime.png','url':'Palyprime'},
    ]
    return render(request, 'check_number.html', {'cards': cards})

def prime(request):
    title='PRIME/NOT PRIME'
    desc='helloooooooo'
    result=None
    if request.method=='POST':
        try:
            n=int(request.POST.get('pn'))
        
            if n>1:
                for val in range(2,n//2+1):
                    if n%val==0:
                        result=f'{n} is not prime no'
                        break
                else:
                    result=f'{n} is prime no'
            else:
                result=f'{n} is not prime no'
        

        except Exception  :
            result='enter valid number..!'

    return render(request,'check_result.html',{'title':title,'result':result,'desc':desc})

def Armstrong_no(request):
    title='ARMSTRONG/NOT ARMSTRONG'
    result=None
    if request.method=='POST':
        try:
            n=int(request.POST.get('pn'))
            Sum=0
            power=len(str(n))
            dup=n
            while n!=0:
                rem=n%10
                Sum+=rem**power
                n//=10
            if dup==Sum:
                result=f'{dup} is armstrong no.'
            else:
                result=f'{dup} is not armstrong no.'
        except Exception  :
            result='enter valid number..!'
            
    return render(request,'check_result.html',{'title':title,'result':result})

def Disarum(request):
    title='DISARUM/NOT DISARUM'
    result=None
    if request.method=='POST':
        try:
            n=int(request.POST.get('pn'))
            Sum=0
            power=len(str(n))
            dup=n
            while n!=0:
                rem=n%10
                Sum+=rem**power
                n//=10
                power-=1
            if dup==Sum:
                result=f'{dup} is disarum no.'
            else:
                result=f'{dup} is not disarum no.'
        except Exception  :
            result='enter valid number..!'
    return render(request,'check_result.html',{'title':title,'result':result})

def Neon(request):
    title='NEON / NOT NEON '
    result=None
    if request.method=='POST':
        try:
            n=int(request.POST['pn'])
            Sum=0
            dup=n
            while n!=0:
                rem=n%10
                Sum+=rem
                n//=10
            if dup%Sum==0:
                result=f'{dup} is Neon no.'
            else:
                result=f'{dup} is not Neon no.'
        except Exception  :
            result='enter valid number..!'
    return render(request,'check_result.html',{'title':title,'result':result})

    
def Spy(request):
    title='SPY / NOT SPY'
    result=None
    if request.method=='POST':
        try:
            n=int(request.POST['pn'])
            Sum=0
            mult=1
            dup=n
            while n!=0:
                rem=n%10
                Sum+=rem
                mult*=rem
                n//=10
            if Sum==mult:
                result=f'{dup} is Spy no.'
            else:
                result=f'{dup} is not Spy no.'
        except Exception  :
            result='enter valid number..!'
    return render(request,'check_result.html',{'title':title,'result':result})



def Perfect(request):
    title='PERFECT / NOT PERFECT'
    result=None
    if request.method=='POST':
        try:
            n=int(request.POST.get('pn') )
            Sum=0
            for val in range(1,n//2+1):
                if n%val==0:
                    Sum+=val
            if Sum==n:
                result=f'{n} is Perfect no.'
            else:
                result=f'{n} is  not Perfect no.'
        except Exception:
            result='enter valid number...!'
    return render(request,'check_result.html',{'title':title,'result':result})

def Emirp(request):
    title='EMIRP / NOT EMIRP'
    result=None
    if request.method=='POST':
        try:
            n=int(request.POST['pn'])
            dup=n
            def reverse(n):
                res=0
                while n!=0:
                    rem=n%10
                    res=res*10+rem
                    n//=10
                return res
            def prime(n):
                if n>1:
                    for val in range(2,n//2+1):
                        if n%val==0:
                            return False
                    return True 
                return False
            rev_num=reverse(n)
            if prime(n) and  prime(rev_num) and rev_num!=dup :
                     result=f'{dup} is Emirp no.'
            else:
                     result=f'{dup} is Not Emirp no.'
        except Exception  :
            result='enter valid number..!'
    return render(request,'check_result.html',{'title':title,'result':result})


def Palyprime(request):
    title='PALYPRIME / NOT PALYPRIME'
    result=None
    if request.method=='POST':
        try:
            n=int(request.POST['pn'])
            dup=n
            def reverse(n):
                res=0
                while n!=0:
                    rem=n%10
                    res=res*10+rem
                    n//=10
                return res
            def prime(n):
                if n>1:
                    for val in range(2,n//2+1):
                        if n%val==0:
                            return False
                    return True 
                return False
            rev_num=reverse(n)
            if prime(n) and  prime(rev_num)  :
                     result=f'{dup} is Palyprime no.'
            else:
                     result=f'{dup} is Not Palyprime no.'
        except Exception  :
            result='enter valid number..!'
    return render(request,'check_result.html',{'title':title,'result':result})



def Reverse(request):
    title='PALYPRIME / NOT PALYPRIME'
    result=None
    if request.method=='POST':
        try:
            n=int(request.POST['pn'])
            dup=n
            def reverse(n):
                res=0
                while n!=0:
                    rem=n%10
                    res=res*10+rem
                    n//=10
                return res
            def prime(n):
                if n>1:
                    for val in range(2,n//2+1):
                        if n%val==0:
                            return False
                    return True 
                return False
            rev_num=reverse(n)
            if prime(n) and  prime(rev_num)  :
                     result=f'{dup} is Palyprime no.'
            else:
                     result=f'{dup} is Not Palyprime no.'
        except Exception  :
            result='enter valid number..!'
    return render(request,'check_result.html',{'title':title,'result':result})






    













    






