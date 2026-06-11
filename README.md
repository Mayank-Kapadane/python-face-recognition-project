# Face Recognition System using Python and OpenCV

A real-time Face Recognition System built with Python and OpenCV that can detect, recognize, and identify human faces from webcam input. This project demonstrates the practical application of Computer Vision, Image Processing, and Machine Learning concepts for biometric identification and security systems.

---

## Project Demo

### Main Menu

![Main Menu](./images/main-menu.png)

### Student Registration

![Student Registration](images/student-registration.png)


### Attendance Management

![Attendance Management](images/attendance-management.png)

(Silly Speling Mistake, Please Ignore: "Attendace" instead of "Attendedance" 😅 )

### Real-Time Recognition

![Real-Time Recognition](images/face-recognition.png)

---

## Features

* Real-time face detection using a webcam
* Face recognition and identification
* Automated dataset generation
* Face training and model creation
* MySQL database integration
* Fast and efficient recognition process
* Easy-to-use Python implementation
* Beginner-friendly Computer Vision project

---

## Technologies Used

* Python
* OpenCV
* NumPy
* MySQL
* Computer Vision
* Image Processing

---

## Project Workflow

1. Register a user.
2. Capture face images from webcam.
3. Store user information in MySQL database.
4. Generate face dataset.
5. Train the recognition model.
6. Detect faces in real time.
7. Identify registered users.

---

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Mayank-Kapadane/face-recogition-with-python.git
cd face-recogition-with-python
```

### 2. Create a Virtual Environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Required Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

Example:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=password
DB_NAME=face_recognition
```

A sample configuration file is already provided:

```text
.env_sample
```

Copy and modify it according to your database configuration.

### 5. Create MySQL Database

```sql
CREATE DATABASE face_recognition;
```

Import the required tables if a SQL script is provided.

### 6. Run the Application

```bash
python main.py
```

---

## Project Structure

```text
face-recogition-with-python/
│
├── dataset/
├── trainer/
├── images/
│   ├── face-detection.png
│   ├── user-registration.png
│   ├── model-training.png
│   └── real-time-recognition.png
│
├── .env_sample
├── main.py
├── train.py
├── requirements.txt
└── README.md
```

---

## Applications

* Attendance Management Systems
* Smart Security Solutions
* Visitor Identification
* Access Control Systems
* AI and Computer Vision Learning Projects

---

## Future Enhancements

* Deep Learning-based Face Recognition
* Multi-face Recognition
* Face Mask Detection
* Attendance Tracking System
* Web-based Dashboard
* Cloud Deployment
* REST API Integration

---

## Learning Outcomes

Through this project, I gained hands-on experience with:

* OpenCV and Computer Vision
* Face Detection and Recognition
* Image Processing Techniques
* Python Development
* MySQL Database Integration
* Real-Time Camera Applications

---

## Author

**Mayank Kapadane**

* GitHub: https://github.com/Mayank-Kapadane

---

## License

This project is open-source and available under the MIT License.
