# ---------- IMPORT MODULES ----------
import pywhatkit as pk
import time
import random
from PIL import Image, ImageDraw

# ---------- WELCOME ----------
print("================================================")
print("            TECHZY INSTITUTE")
print("         Learn Today, Lead Tomorrow")
print("================================================")

# ---------- USER DETAILS ----------
name = input("\nENTER YOUR NAME : ")
age = int(input("ENTER YOUR AGE : "))
education = input("ENTER YOUR EDUCATION : ")

mobile = input("\nENTER YOUR WHATSAPP NUMBER (+91...) : ")

# ---------- COURSE DATABASE ----------
courses = {

    "data science": [
        {"name": "Data Science Master Program", "price": 8000, "duration": "long"},
        {"name": "Artificial Intelligence", "price": 9000, "duration": "long"}
    ],

    "data analyst": [
        {"name": "Data Analyst with Python", "price": 6000, "duration": "short"},
        {"name": "Advanced Data Analytics", "price": 7500, "duration": "long"}
    ],

    "full stack": [
        {"name": "Python Full Stack Development", "price": 8500, "duration": "long"},
        {"name": "Java Full Stack Development", "price": 9000, "duration": "long"}
    ],

    "technology": [
        {"name": "Cyber Security", "price": 7000, "duration": "short"},
        {"name": "Cloud Computing (AWS Basics)", "price": 6500, "duration": "short"},
        {"name": "UI/UX Design", "price": 5000, "duration": "short"}
    ]
}

# ---------- SEND ALL COURSES ----------
def send_all_courses():

    message = " TECHZY INSTITUTE - AVAILABLE COURSES\n\n"

    for category, course_list in courses.items():

        message += f"----- {category.upper()} -----\n"

        for c in course_list:

            message += f"{c['name']} - ₹{c['price']}\n"

        message += "\n"

    if mobile.startswith("+91") and len(mobile) == 13:

        print("\n Opening WhatsApp Web...")

        pk.sendwhatmsg_instantly(mobile, message, wait_time=10)

        print(" Course details sent successfully")

        time.sleep(5)

    else:

        print(" Invalid mobile number")
        exit()

# ---------- SEND COURSE LIST ----------
send_all_courses()

# ---------- CLIENT CONFIRMATION ----------
confirm = input("\nDID YOU CHECK THE COURSE DETAILS? (yes/no) : ")

if confirm.lower() != "yes":

    print(" THANK YOU! VISIT AGAIN")
    exit()

# ---------- USER INTEREST ----------
print("\nSELECT YOUR INTEREST")

print("1. Data Science")
print("2. Data Analyst")
print("3. Full Stack")
print("4. Technology")

interest_choice = int(input("ENTER CHOICE : "))

duration_pref = input("PREFERRED DURATION (short/long) : ").lower()

interest_map = {

    1: "data science",
    2: "data analyst",
    3: "full stack",
    4: "technology"

}

interest = interest_map.get(interest_choice)

# ---------- COURSE RECOMMENDATION ----------
def recommend():

    available_courses = courses[interest]

    matches = []

    for course in available_courses:

        if course["duration"] == duration_pref:

            matches.append(course)

    return matches

recommended_courses = recommend()

if not recommended_courses:
    print("\n  No RECOMMENDED COURSES FOR THIS DURATION")

    exit()

    recommended_courses = courses[interest]

# ---------- DISPLAY COURSES ----------
print("\n RECOMMENDED COURSES")

for i, c in enumerate(recommended_courses, start=1):

    print(f"{i}. {c['name']} - ₹{c['price']}")

# ---------- SEND RECOMMENDED COURSES ----------
msg = " TECHZY INSTITUTE - RECOMMENDED COURSES\n\n"

for c in recommended_courses:

    msg += f"{c['name']} - ₹{c['price']}\n"

send_choice = input("\nSEND RECOMMENDED COURSES TO WHATSAPP? (yes/no) : ")

if send_choice.lower() == "yes":

    if mobile.startswith("+91") and len(mobile) == 13:

        pk.sendwhatmsg_instantly(mobile, msg, wait_time=10)

        print(" Recommended courses sent")

# ---------- DEMO CLASS ----------
def demo_class():

    demo = input("\nDO YOU NEED DEMO CLASS? (yes/no) : ")

    if demo.lower() == "yes":

        demo_date = input("ENTER DEMO DATE (DD/MM/YYYY) : ")

        print("\nAVAILABLE SLOTS")
        print("1. 10:00 AM - 10:30 AM")
        print("2. 2:00 PM - 2:30 PM")
        print("3. 6:00 PM - 6:30 PM")

        slot_choice = int(input("SELECT SLOT NUMBER : "))

        if slot_choice == 1:

            slot = "10:00 AM - 10:30 AM"

        elif slot_choice == 2:

            slot = "2:00 PM - 2:30 PM"

        elif slot_choice == 3:

            slot = "6:00 PM - 6:30 PM"

        else:

            slot = "No Slot Selected"

        meet_link = "https://meet.google.com/pxz-gfiy-nou"

        demo_msg = f"""
🎓 TECHZY INSTITUTE - DEMO CLASS

Date : {demo_date}

Slot : {slot}

Google Meet Link :
{meet_link}
"""

        pk.sendwhatmsg_instantly(mobile, demo_msg, wait_time=10)

        print(" Demo details sent to WhatsApp")


demo_class()




# ---------- ENROLLMENT ----------
def enroll():

    choice = input("\nDO YOU WANT TO ENROLL? (yes/no) : ")

    if choice.lower() == "yes":

        global client_name, selected_course

        client_name = input("ENTER YOUR FULL NAME : ")

        course_num = int(input("SELECT COURSE NUMBER : "))

        selected_course = recommended_courses[course_num - 1]

        payment()

    else:

        print(" THANK YOU!")

        #student id
student_id = "STU" + str(random.randint(1000, 9999))

print("\n YOUR STUDENT ID :", student_id)

# ---------- CREATE BILL IMAGE USING PIL ----------
def create_bill(final_amount, discount, emi_months, emi_amount):

    img = Image.new("RGB", (800, 600), color=(230, 240, 255))

    d = ImageDraw.Draw(img)

    # HEADER
    d.rectangle((0, 0, 800, 100), fill=(0, 51, 102))

    d.text((250, 30), "TECHZY INSTITUTE", fill="white")

    d.text((260, 65), "COURSE PAYMENT BILL", fill="yellow")

    # DETAILS BOX
    d.rectangle((40, 130, 760, 500), outline="blue", width=4)

    # DETAILS
    d.text((70, 160), f"Student ID           : {student_id}", fill="black")

    d.text((70, 200), f"Student Name     : {client_name}", fill="darkblue")

    d.text((70, 240), f"Course Name      : {selected_course['name']}", fill="purple")

    d.text((70, 280), f"Original Amount  : ₹{selected_course['price']}", fill="red")

    d.text((70, 320), f"Discount Amount : ₹{discount}", fill="green")

    d.text((70, 360), f"Final Amount       : ₹{final_amount}", fill="blue")

    d.text((70, 400), f"EMI Months         : {emi_months}", fill="brown")

    d.text((70, 440), f"Monthly EMI        : ₹{round(emi_amount,2)}", fill="darkgreen")

    # SUCCESS BOX
    d.rectangle((220, 520, 580, 570), fill=(34, 139, 34))

    d.text((290, 535), " PAYMENT SUCCESSFUL", fill="white")

    # FOOTER
    d.text((250, 585), " Learn Today, Lead Tomorrow", fill="darkred")

    img.save("bill.png")

    print(" Bill Image Created")

# ---------- PAYMENT ----------
def payment():

    print("\n PAYMENT METHODS")

    print("1. GPay")
    print("2. Cash")

    pay = int(input("SELECT OPTION : "))

    total_amount = selected_course["price"]

    # ---------- DISCOUNT ----------
    discount = 0

    print("\nAVAILABLE DISCOUNTS")

    print("1. Referral Discount")
    print("2. College Student Discount")
    print("3. Discount Code")
    print("4. No Discount")

    discount_choice = int(input("SELECT OPTION : "))

    # ---------- REFERRAL ----------
    if discount_choice == 1:

        referral = input("ENTER REFERRAL CODE : ")

        if referral == "REFER100":

            discount = total_amount * 0.10

            print(" Referral Discount Applied")

        else:

            print(" Invalid Referral Code")

    # ---------- COLLEGE ----------
    elif discount_choice == 2:

        college = input("ENTER COLLEGE NAME : ")

        student_college_id = input("ENTER COLLEGE ID : ")

        if college != "" and student_college_id != "":

            discount = total_amount * 0.15

            print(" College Student Discount Applied")

    # ---------- COUPON ----------
    elif discount_choice == 3:

        code = input("ENTER DISCOUNT CODE : ")

        if code == "SAVE20":

            discount = total_amount * 0.20

            print(" Coupon Discount Applied")

        else:

            print(" Invalid Coupon Code")

    else:

        print("No Discount Applied")

    # ---------- FINAL AMOUNT ----------
    final_amount = total_amount - discount

    # ---------- EMI OPTIONS ----------
    print("\n PAYMENT PLAN")

    print("1. Full Payment")
    print("2. 2 Months EMI")
    print("3. 3 Months EMI")

    emi_choice = int(input("SELECT OPTION : "))

    if emi_choice == 1:

        emi_months = 1
        emi_amount = final_amount

    elif emi_choice == 2:

        emi_months = 2
        emi_amount = final_amount / 2

    elif emi_choice == 3:

        emi_months = 3
        emi_amount = final_amount / 3

    else:

        print(" Invalid Option")
        payment()

    print("\nEMI DETAILS")

    print("Total Amount :", final_amount)

    print("EMI Months   :", emi_months)

    print("Monthly EMI  : ₹", round(emi_amount, 2))


    # ---------- GPAY ----------
    if pay == 1:

        upi_id = "yourupiid@okaxis"

        payment_msg = f"""
  TECHZY INSTITUTE PAYMENT

Student ID : {student_id}

Course : {selected_course['name']}

Monthly EMI : ₹{round(emi_amount,2)}

UPI ID :
{upi_id}
"""

        pk.sendwhatmsg_instantly(mobile, payment_msg, wait_time=10)

        print("Payment details sent to WhatsApp")
        time.sleep(5)

        amount = float(input("\nENTER PAID EMI / FULL AMOUNT : ₹"))

        if amount == round(emi_amount, 2):

            print("PAYMENT SUCCESSFUL")

            create_bill(final_amount, discount, emi_months, emi_amount)

            certificate = input("\nDO YOU NEED CERTIFICATE? (yes/no) : ")

            if certificate.lower() == "yes":

                print(" Certificate Request Noted")

            else:

                print("Certificate not required")

            # SEND IMAGE TO WHATSAPP
            pk.sendwhats_image(
                mobile,
                "bill.png",
                "TECHZY INSTITUTE PAYMENT BILL"
            )

            print(" Bill image sent to WhatsApp")

        else:

            print(" Wrong Amount")
            payment()

    # ---------- CASH ----------
    elif pay == 2:

        print("\nCASH PAYMENT SELECTED")

        create_bill(final_amount, discount, emi_months, emi_amount)

        pk.sendwhats_image(
            mobile,
            "bill.png",
            " TECHZY INSTITUTE PAYMENT BILL"
        )

        print("Bill sent to WhatsApp")

    else:

        print("Invalid Option")
        payment()

# ---------- RUN ----------
enroll()