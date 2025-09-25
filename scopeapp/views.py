from django.shortcuts import render,redirect
from .models import Registration, Hobby
from django.core.mail import EmailMessage,send_mail
import random
from .models import CourseTable


def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

from django.shortcuts import render
from django.core.mail import EmailMessage
from .models import Registration, Hobby

def services(request):
    if request.method == "POST":
        namefirst = request.POST.get("FIRSTNAME")
        namelast = request.POST.get("LASTNAME")
        gender = request.POST.get("gender")
        dateofbirth = request.POST.get("DOB")
        emailid = request.POST.get("EmailID")
        request.session['email'] = emailid
        country = request.POST.get("country")
        state = request.POST.get("state")
        city = request.POST.get("city")
        phonenumber = request.POST.get("PhoneNumber")
        hobbies = request.POST.getlist("Hobby")
        filess = request.FILES.get("image") 

        myemail = "aroshinichristo@gmail.com"
        subject = "Welcome to SCOPE INDIA !!"
        body = f"Hi {namefirst},\nThank You for Registering on our website!!\nYour Name: {namefirst}\nEmail: {emailid}\n\nBest regards,\nSCOPE INDIA"
        mail = EmailMessage(subject, body, myemail, [emailid])
        mail.send()

        subjectmodel = Registration(
            firstname=namefirst,
            lastname=namelast,
            gender=gender,
            Date_of_birth=dateofbirth,
            country=country,
            state=state,
            city=city,
            Email=emailid,
            phone=phonenumber,
            files=filess
        )
        subjectmodel.save()

        for hobby_name in hobbies:
            hobby, _ = Hobby.objects.get_or_create(name=hobby_name)
            subjectmodel.hobbies.add(hobby)

    return render(request, "services.html")


def team(request):
    if request.method == 'POST':
        email = request.POST.get('Emailz', '').strip()
        password = request.POST.get('Passwordz', '').strip()

        if not email or not password:
            return render(request, 'team.html', {'error': 'Email and Password are required'})

        try:
            user = Registration.objects.get(Email=email)
            if user.password == password:  
                request.session['user_id'] = user.id  
                return redirect('dashboard')  
            else:
                return render(request, 'team.html', {'error': 'Invalid password'})
        except Registration.DoesNotExist:
            return render(request, 'team.html', {'error': 'User does not exist'})

    return render(request, 'team.html')


def contact(request):
    if request.method == "POST":
        nameyour = request.POST.get('name')
        emailyour = request.POST.get('emailz')
        yoursubject = request.POST.get('subject')
        yourmessage = request.POST.get('message')
        myemail = 'aroshinichristo@gmail.com'
        subject = f"Message from {nameyour}: {yoursubject}"
        body = f"Name: {nameyour}\nEmail: {emailyour}\n\nMessage:\n{yourmessage}"
        mailsending = EmailMessage(subject, body, myemail, [emailyour])
        mailsending.send()
        print(body)

    return render(request, 'contact.html')

def first(request):
    if request.method == 'POST':
            otp_send = str(random.randint(100000, 999999))
            get_mail = request.POST.get('email')
            user_email=Registration.objects.get(Email=get_mail)   
            if user_email:
                user_email.otp=otp_send
                user_email.save()
            subjects = "Your OTP Code for Registration"
            messages = f"Hello,\n\nYour OTP code is {otp_send}. Please enter this on the verification page.\n\nBest regards,\nSCOPE INDIA"
            from_email = 'aroshinichristo@gmail.com' 
            send_mail(subjects, messages,from_email,[get_mail])
            return redirect('otp')
    return render(request, 'first.html')


def forget(request):
    if request.method == 'POST':
        get_mail = request.POST.get('email')

        if not get_mail:  
            return render(request, 'forget.html', {'error': 'Please fill the email field'})

        try:
            user_email = Registration.objects.get(Email=get_mail)
            otp_send = str(random.randint(100000, 999999))
            user_email.otp = otp_send
            user_email.save()

            subjects = "Your OTP Code for Registration"
            messages = f"Hello,\n\nYour OTP code is {otp_send}. Please enter this on the verification page.\n\nBest regards,\nSCOPE INDIA"
            from_email = 'aroshinichristo@gmail.com'
            send_mail(subjects, messages, from_email, [get_mail])

            return redirect('otp')
        except Registration.DoesNotExist:
            return render(request, 'forget.html', {'error': 'Email not found. Please enter a registered email.'})

    return render(request, 'forget.html')


def otp(request):
    if request.method == 'POST':
        get_otp=request.POST.get('OTP')
        get_password=request.POST.get('SetPassword')
        request.session['Pass'] = get_password
        user_pass=Registration.objects.get(otp=get_otp)
        if user_pass:
            user_pass.password=get_password
            user_pass.save()
            return redirect ('team')
    return render(request, 'otp.html')

def dashboard(request):
    email = request.session.get('email')
    if email :
        user = Registration.objects.get(Email=email)
        return render(request,'Dashboard_Html\dashboard.html',{'user':user})
    return render(request,'Dashboard_Html\dashboard.html')

def colors(request):
    email = request.session.get('email')
    if email:
        try:
            user = Registration.objects.get( Email=email)  
            return render(request, 'Dashboard_Html\colors.html', {'user': user}) 
        except Registration.DoesNotExist:
            return redirect('team')
    return render(request,'Dashboard_Html\colors.html')

def borders(request):
    email = request.session.get('email')
    internships = CourseTable.objects.all()
    user = None  

    if email:
        try:
            user = Registration.objects.get(Email=email)
        except Registration.DoesNotExist:
            return redirect('team')
    
    return render(request, 'borders.html', {'internships': internships, 'user': user})

   

def animations(request):
    email = request.session.get('users_email')
    user = None
    selected_internships = []

    if email:
        try:
            user = Registration.objects.get(Email=email)
        except Registration.DoesNotExist:
            return redirect('properties')

    if request.method == "POST":
        selected_ids = request.POST.getlist('selected_internships') 
        selected_internships = CourseTable.objects.filter(id__in=selected_ids)

        if selected_internships and user:
            selected_data = [
                {
                    "id": internship.id,
                    "title": internship.title,
                    "description": internship.description,
                    "fee": internship.fee
                }
                for internship in selected_internships
            ]

            user.data = {"selected_internships": selected_data}
            user.save()

    return render(request, 'animations.html', {
        'user': user,
        'selected_internships': selected_internships
    })


def passwords(request):
    email = request.session.get('email')
    error_messages = {}
    if request.method == 'POST':
        oldpass = request.POST.get('old_password')
        newpass = request.POST.get('new_password')

        if not oldpass:
            error_messages['old_password_error'] = 'Please enter the Old password!'
        if not newpass:
            error_messages['password_error'] = 'Please set a new password!'

        if not error_messages:
            try:
                user_pass = Registration.objects.get(password=oldpass)   
                user_pass.password = newpass  
                user_pass.save()
                return redirect('team') 
               
            except Registration.DoesNotExist:
                error_messages['old_password_error'] = 'User not found.'
    if email:
        try:
            user = Registration.objects.get( Email=email)  
            return render(request, 'passwords.html', {'user': user}) 
        except Registration.DoesNotExist:
            return redirect('team')

    return render(request, 'passwords.html', {'errors': error_messages})
    
from django.shortcuts import render, redirect
from datetime import datetime

def register(request):
    email = request.session.get('email')
    user = None  
    
    if email:
        try:
            user = Registration.objects.get(Email=email)  
            if user.Date_of_birth:
                user.Date_of_birth = user.Date_of_birth.strftime("%Y-%m-%d")  
            
            return render(request, 'register.html', {'user': user}) 
        except Registration.DoesNotExist:
            return redirect('team')

    return render(request, 'register.html', {"user": user})


from django.shortcuts import render, redirect
from django.core.mail import send_mail
from .models import Registration
import logging

logger = logging.getLogger(__name__)


def make(request):
    message = ""
    success = False

    email = request.session.get('email')
    if not email:
        message = "Session expired. Please log in again."
        return redirect('team')  

    try:
        user = Registration.objects.get(Email=email)
        if user.Date_of_birth:
            user.Date_of_birth = user.Date_of_birth.strftime("%Y-%m-%d")  
    except Registration.DoesNotExist:
        return redirect('team')

    if request.method == 'POST':
        email_id = request.POST.get('EmailID')
        
        if not email_id:
            message = "Email ID is missing in the request."
            return render(request, 'make.html', {'user': user, 'message': message, 'success': False})

        try:
            studentobj = Registration.objects.get(Email=email_id)  

            studentobj.firstname = request.POST.get('Firstname', studentobj.firstname)
            studentobj.lastname = request.POST.get('Lastname', studentobj.lastname)
            
            dob = request.POST.get('DOB')
            if dob:  
                try:
                    studentobj.Date_of_birth = datetime.strptime(dob, "%Y-%m-%d").date() 
                except ValueError:
                    message = "Invalid date format. Please use YYYY-MM-DD."
                    return render(request, 'make.html', {'user': user, 'message': message, 'success': False})

            studentobj.Email = request.POST.get('EmailID', studentobj.Email)
            studentobj.phone = request.POST.get('PhoneNumber', studentobj.phone)
            studentobj.gender = request.POST.get('gender', studentobj.gender)
            studentobj.country = request.POST.get('country', studentobj.country)
            studentobj.state = request.POST.get('state', studentobj.state)
            studentobj.city = request.POST.get('city', studentobj.city)

            hobbies = request.POST.getlist('hobbies')
            if hobbies:
                studentobj.hobbies.set(hobbies)  
            studentobj.save()
            print(studentobj.Date_of_birth.strftime("%Y-%m-%d"))  
            
            subject = "Your Profile Has Been Updated!"
            from_email = 'aroshinichristo@gmail.com'
            message_body = f"Hi {studentobj.firstname} {studentobj.lastname},\n\nYour profile has been successfully updated.\n\nBest regards,\nSCOPE INDIA"
            send_mail(subject, message_body, from_email, [email])

            message = "Profile updated successfully!"
            success = True

        except Registration.DoesNotExist:
            message = "Email not found. No update performed."
            success = False

    return render(request, 'make.html', {'user': user, 'message': message, 'success': success})
