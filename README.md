# smart-door-lock-pico

Smart Door Locking System using Raspberry Pi Pico with Face Detection \& Voice Recognition



\# 🔐 Smart Door Lock System using Raspberry Pi Pico



\## 📌 Project Overview

This project implements a \*\*Smart Door Lock System\*\* using Raspberry Pi Pico that enhances home security through \*\*face detection and voice recognition\*\*. The system identifies authorized users and unlocks the door automatically, providing a secure and contactless access solution.



\---



\## 🎯 Objective

\- To design a smart security system using IoT concepts  

\- To integrate \*\*face recognition\*\* and \*\*voice command\*\* for authentication  

\- To provide a low-cost and efficient smart doorbell/lock system  



\---



\## 🧰 Components Used

\- Raspberry Pi Pico  

\- Camera Module (for face detection)  

\- Microphone (for voice input)  

\- Relay Module / Servo Motor (for door lock control)  

\- Speaker (optional)  

\- Power Supply  



\---



\## ⚙️ Software Requirements

\- Python  

\- OpenCV (for face detection)  

\- Vosk (for voice recognition)  

\- Required Python libraries  



\---



\## 🚀 Features

\- 👤 Face Detection for user authentication  

\- 🎤 Voice Command Recognition  

\- 🔐 Automatic Door Lock/Unlock  

\- ⚡ Real-time processing  

\- 💰 Low-cost implementation  



\---



\## 🔄 Working Principle

1\. The system continuously monitors input from the camera.  

2\. When a face is detected, it checks if the person is authorized.  

3\. Simultaneously, voice commands are processed using Vosk.  

4\. If authentication is successful → Door unlocks.  

5\. If not → Access is denied.  



\---



\## 📂 Project Structure

IoT\_Project/

│── face\_detect.py

│── smart\_door.py

│── voice\_command.py

│── README.md

│── .gitignore







\---



\## ⚠️ Important Note (Model Download)

The voice recognition model is not included due to large size.



👉 Download from:

https://alphacephei.com/vosk/models



👉 Use model:

vosk-model-small-en-us-0.15



👉 Extract and place it in project folder:



IoT\_Project/vosk-model-small-en-us-0.15/







\---



\## 📸 Output





\---



\## 🔮 Future Scope

\- Mobile App Integration  

\- Cloud-based monitoring  

\- OTP-based authentication  

\- IoT dashboard using ThingSpeak or Blynk  



\---



\## 📚 Conclusion

The Smart Door Lock System provides a secure and intelligent solution for modern homes by combining IoT with AI-based authentication techniques like face detection and voice recognition.



\---



\## 👨‍💻 Author

\- Pranav Patole

