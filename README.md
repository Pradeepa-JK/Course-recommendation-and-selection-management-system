# Course Recommendation and WhatsApp Billing System


The Course Recommendation and WhatsApp Billing System is a Python-based application developed for educational institutions and training centers. The system helps students explore available courses, receive course recommendations based on their interests, select courses, choose payment methods, and receive course details and billing information through WhatsApp.

This project automates the admission and communication process, reducing manual work and improving efficiency.

## Features

* Student Registration
* Course Management
* Course Recommendation
* Course Selection
* Payment Processing
* EMI Payment Option
* WhatsApp Notifications
* Bill Generation
* Automated Communication

## Technologies Used

* Python
* PyWhatKit
* Datetime
* Random
* Time


## Implementation Steps

### Step 1: Import Required Modules

The project imports the required Python libraries for WhatsApp automation, date handling, bill generation, and execution control.

### Step 2: Create Course Database

A dictionary is used to store course categories, course names, and fees.

### Step 3: Collect Student Details

The system collects the student's name, age, education, and WhatsApp number.

### Step 4: Display Available Courses

All available courses and their fees are displayed.

### Step 5: Send Course Details

The complete course list is sent to the student's WhatsApp number.

### Step 6: Recommend Courses

The student selects an area of interest, and the system recommends courses from the selected category.

### Step 7: Course Selection

The student selects a preferred course from the recommended list.

### Step 8: Payment Processing

The student can choose either Full Payment or EMI Payment.

### Step 9: Payment Confirmation

The institution confirms whether payment has been completed.

### Step 10: Bill Generation

The system generates a bill containing payment and course details.

### Step 11: Send Bill via WhatsApp

The generated bill is automatically sent to the student's WhatsApp number.

## System Workflow

```text
Start
│
├── Student Registration
│
├── Display Available Courses
│
├── Send Course Details via WhatsApp
│
├── Select Interest
│
├── Course Recommendation
│
├── Course Selection
│
├── Payment Method Selection
│
├── Payment Confirmation
│
├── Bill Generation
│
└── Send Bill via WhatsApp
│
End
```

## Project Structure

```text
Course-Recommendation-System/
│
├── main.py
├── README.md
├── requirements.txt
├── Course_Recommendation_System.pptx
│
├── Screenshots/
│   ├── welcome_screen.png
│   ├── course_list.png
│   ├── recommendation.png
│   ├── payment.png
│   └── bill.png
```

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/Course-Recommendation-System.git
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python main.py
```

## Requirements

```text
pywhatkit
Pillow
pyautogui
```

## Future Enhancements

* Student ID Generation
* PDF Bill Generation
* Excel Database Integration
* Email Notifications
* Admin Dashboard
* Online Payment Gateway
* Database Connectivity
* Placement Management Module

## Applications

* Educational Institutions
* Training Centers
* Coaching Academies
* Skill Development Centers

