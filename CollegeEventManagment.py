def StudentInfo():
    student_name = input("Enter Student Name: ")
    student_id = input("Enter Student ID: ")
    student_email = input("Enter Student Email: ")
    student_phone = input("Enter Student Phone Number: ")
    
    student_info = {
        "Name": student_name,
        "ID": student_id,
        "Email": student_email,
        "Phone": student_phone
    }
    
    return student_info

def EventInfo():
    event_name = input("Enter Event Name: ")
    event_date = input("Enter Event Date: ")
    event_time = input("Enter Event Time: ")
    event_location = input("Enter Event Location: ")
    
    event_info = {
        "Name": event_name,
        "Date": event_date,
        "Time": event_time,
        "Location": event_location
    }
    
    return event_info

def main():
    student_info = StudentInfo()
    event_info = EventInfo()
    
    print("Student Information:")
    for key, value in student_info.items():
        print(f"{key}: {value}")
    
    print("\nEvent Information:")
    for key, value in event_info.items():
        print(f"{key}: {value}")
    
    print("\nRegistration Successful!")

def MarksInfo():
    student_id = input("Enter Student ID for Marks Entry: ")
    subject = input("Enter Subject Name: ")
    marks = input("Enter Marks Obtained: ")
    
    marks_info = {
        "Student ID": student_id,
        "Subject": subject,
        "Marks": marks
    }
    
    return marks_info

def ParticipationInfo():
    student_id = input("Enter Student ID for Participation Entry: ")
    event_name = input("Enter Event Name: ")
    participation_status = input("Enter Participation Status (e.g., Attended, Not Attended): ")
    
    participation_info = {
        "Student ID": student_id,
        "Event Name": event_name,
        "Participation Status": participation_status
    }
    
    return participation_info

def AttendanceInfo():
    student_id = input("Enter Student ID for Attendance Entry: ")
    date = input("Enter Date of Attendance: ")
    attendance_status = input("Enter Attendance Status (e.g., Present, Absent): ")

    attendance_info = {
        "Student ID": student_id,
        "Date": date,
        "Attendance Status": attendance_status
    }

    return attendance_info

def ParticipationCertificates():
    student_id = input("Enter Student ID for Certificate Generation: ")
    event_name = input("Enter Event Name: ")
    certificate_status = input("Enter Certificate Status (e.g., Issued, Not Issued): ")

    certificate_info = {
        "Student ID": student_id,
        "Event Name": event_name,
        "Certificate Status": certificate_status
    }

    return certificate_info

def main():
    while True:
        print("\nCollege Event Management System")
        print("1. Register Student")
        print("2. Enter Event Information")
        print("3. Enter Marks Information")
        print("4. Enter Participation Information")
        print("5. Enter Attendance Information")
        print("6. Generate Participation Certificates")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ")

        if choice == '1':
            student_info = StudentInfo()
            print("\nStudent Information:")
            for key, value in student_info.items():
                print(f"{key}: {value}")
            print("\nRegistration Successful!")
        
        elif choice == '2':
            event_info = EventInfo()
            print("\nEvent Information:")
            for key, value in event_info.items():
                print(f"{key}: {value}")
        
        elif choice == '3':
            marks_info = MarksInfo()
            print("\nMarks Information:")
            for key, value in marks_info.items():
                print(f"{key}: {value}")
        
        elif choice == '4':
            participation_info = ParticipationInfo()
            print("\nParticipation Information:")
            for key, value in participation_info.items():
                print(f"{key}: {value}")
        
        elif choice == '5':
            attendance_info = AttendanceInfo()
            print("\nAttendance Information:")
            for key, value in attendance_info.items():
                print(f"{key}: {value}")
        
        elif choice == '6':
            certificate_info = ParticipationCertificates()
            print("\nCertificate Information:")
            for key, value in certificate_info.items():
                print(f"{key}: {value}")
        
        elif choice == '7':
            print("Exiting the system. Goodbye!")
            break
        
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()