# 🕵️ The Snitch: Local Honey-Folder (HIDS)

![Python](https://img.shields.io/badge/Python-3.x-blue?style=flat-square)
![Status](https://img.shields.io/badge/Status-Active-green?style=flat-square)
![Category](https://img.shields.io/badge/Category-Security%20%2F%20Forensics-red?style=flat-square)

## 📜 Overview
**The Snitch** is a Proof-of-Concept (PoC) for a **Host-Based Intrusion Detection System (HIDS)** with active defense capabilities. 

Unlike standard file monitors that simply log events, The Snitch acts as a "Honey-Folder." It monitors a designated directory for unauthorized modifications. When an intrusion is detected (e.g., a file is changed or deleted), the system triggers a **forensic analysis** to determine exactly what data was altered and simultaneously activates the machine's webcam to **capture visual evidence** of the intruder.

This tool demonstrates key cybersecurity concepts: **File Integrity Monitoring (FIM)**, **Event-Driven Security**, and **Digital Forensics**.

## ✨ Features
* **Real-Time Surveillance:** Uses the `watchdog` library to hook into OS-level file system events for instant detection.
* **Forensic Diffing:** Automatically compares the pre-change and post-change file states, highlighting added (green) or removed (red) text line-by-line.
* **Active Evidence Collection:** Silently activates the webcam using `OpenCV` to capture a timestamped photo of the user at the exact moment of modification.
* **Binary Safety:** Smart filtering to prevent crashes when monitoring non-text files (images, executables).
* **Local-Only Operation:** Runs entirely offline for privacy; all evidence is stored locally in a hidden folder.

## 🛠️ Technology Stack
* **Python 3.10+**
* **Watchdog** (Filesystem Event Monitoring)
* **OpenCV** (Computer Vision / Hardware Access)
* **Difflib** (Data Comparison Algorithms)

## 🚀 Installation

1.  **Clone the Repository**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/The-Snitch.git](https://github.com/YOUR_USERNAME/The-Snitch.git)
    cd The-Snitch
    ```

2.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```
    *(Note: Ensure you have `opencv-python` and `watchdog` listed in your requirements.txt)*

3.  **Run the Tool**
    ```bash
    python snitch.py
    ```

## 🎮 How to Use (The Demo)

1.  Run the script. It will automatically create a folder named `HoneyFolder` and `Evidence`.
2.  Open `HoneyFolder` and create a text file (e.g., `passwords.txt`).
3.  **The "Attack":** Open that text file, change a few lines, and hit **Save**.
4.  **The Response:**
    * Check your terminal: You will see a detailed "Diff" of what you changed.
    * Check the `Evidence` folder: You will see a timestamped "Mugshot" of yourself taken the moment you hit save.

## 🧠 How It Works (Technical Logic)
The tool relies on an **Event-Driven Architecture**. Instead of constantly scanning the hard drive (polling), which is slow, it registers a `FileSystemEventHandler`.

1.  **Baseline:** On startup, the script reads all files in the target directory and caches their content in memory (Dictionary Hash Map).
2.  **Trigger:** When the OS signals a `file.modified` event, the script intercepts it.
3.  **Comparison:** It retrieves the "Old" content from memory and reads the "New" content from the disk, running a `unified_diff` algorithm.
4.  **Capture:** It utilizes `cv2.VideoCapture(0)` to frame-grab from the primary video interface before releasing the hardware resource.

## ⚠️ Disclaimer
**This project is for Educational Purposes Only.** Using this software to monitor users without their knowledge or consent may violate privacy laws (such as GDPR or CCPA). This tool is intended to be run on your own equipment to demonstrate security concepts. The author is not responsible for any misuse of this code.

---
Rafiq Nadaf