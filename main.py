#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import time
import os
import difflib
import datetime
import cv2  # This is the OpenCV library for the camera
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from colorama import Fore, Style, init

# 1. Initialize Colorama (makes text colors work on all systems)
init(autoreset=True)

# 2. Configuration - These are the folders we will use
MONITOR_FOLDER = "./HoneyFolder"
EVIDENCE_FOLDER = "./Evidence"

class TheSnitch(FileSystemEventHandler):
    """
    This class is the 'Security Guard'. It waits for file system events.
    """
    
    def __init__(self):
        # We need a memory (cache) to store what files looked like BEFORE the change.
        self.file_cache = {} 
        self._sync_cache()

    def _sync_cache(self):
        """
        When the program starts, read all existing files so we know their 'normal' state.
        """
        if not os.path.exists(MONITOR_FOLDER):
            os.makedirs(MONITOR_FOLDER)

        # Loop through every file in the folder and save its content to memory
        for root, dirs, files in os.walk(MONITOR_FOLDER):
            for file in files:
                file_path = os.path.join(root, file)
                self.update_cache(file_path)

    def update_cache(self, file_path):
        """Helper to read a file and save it to our memory."""
        content = self.read_file_safe(file_path)
        if content is not None:
            self.file_cache[file_path] = content

    def read_file_safe(self, file_path):
        """
        Try to read a file. If it's an image or binary, ignore it so we don't crash.
        """
        if not os.path.exists(file_path):
            return None
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.readlines()
        except UnicodeDecodeError:
            return "BINARY_FILE" # It's an image or exe, not text
        except Exception as e:
            print(f"Error reading file: {e}")
            return None

    def take_evidence_photo(self):
        """
        SECRET WEAPON: Turns on the webcam and takes a picture.
        """
        # Create the Evidence folder if it doesn't exist
        if not os.path.exists(EVIDENCE_FOLDER):
            os.makedirs(EVIDENCE_FOLDER)

        print(f"{Fore.CYAN}[*] SNAP! Taking evidence photo...{Style.RESET_ALL}")
        
        # 0 is usually the default laptop webcam
        cam = cv2.VideoCapture(0)
        
        if cam.isOpened():
            ret, frame = cam.read()
            if ret:
                # Create a filename with the current time
                timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
                filename = os.path.join(EVIDENCE_FOLDER, f"intruder_{timestamp}.jpg")
                
                # Save the image
                cv2.imwrite(filename, frame)
                print(f"{Fore.GREEN}[+] Photo saved to: {filename}{Style.RESET_ALL}")
            cam.release() # Turn the camera off
        else:
            print(f"{Fore.RED}[!] Could not access webcam. Is it blocked?{Style.RESET_ALL}")

    def on_modified(self, event):
        """
        This runs AUTOMATICALLY whenever a file is changed.
        """
        if event.is_directory:
            return

        filepath = event.src_path
        filename = os.path.basename(filepath)

        print(f"\n{Fore.MAGENTA}[!] ALERT: File Modification Detected: {filename}{Style.RESET_ALL}")
        
        # Get the New content from the disk
        new_content = self.read_file_safe(filepath)
        # Get the Old content from our memory
        old_content = self.file_cache.get(filepath, [])

        # Compare them (The Forensic Analysis)
        if new_content and old_content and new_content != "BINARY_FILE":
            print(f"{Fore.BLUE}--- Forensic Diff Analysis ---{Style.RESET_ALL}")
            
            diff = difflib.unified_diff(
                old_content, 
                new_content, 
                fromfile='Original', 
                tofile='Modified', 
                lineterm=''
            )

            # Print the difference in colors
            for line in diff:
                if line.startswith('+') and not line.startswith('+++'):
                    print(f"{Fore.GREEN}{line}{Style.RESET_ALL}") # Green for Added
                elif line.startswith('-') and not line.startswith('---'):
                    print(f"{Fore.RED}{line}{Style.RESET_ALL}")   # Red for Deleted
                else:
                    print(line)
        
        # Update memory for the next change
        if new_content:
            self.file_cache[filepath] = new_content

        # ACTIVATE DEFENSE
        self.take_evidence_photo()

if __name__ == "__main__":
    # Setup
    if not os.path.exists(MONITOR_FOLDER):
        os.makedirs(MONITOR_FOLDER)
    
    print(f"{Fore.YELLOW}[*] Creating HoneyFolder at {MONITOR_FOLDER}{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}[*] Put some text files in there to bait the intruder!{Style.RESET_ALL}")

    # Start the Watchdog
    event_handler = TheSnitch()
    observer = Observer()
    observer.schedule(event_handler, path=MONITOR_FOLDER, recursive=False)
    
    observer.start()
    print(f"{Fore.GREEN}[✓] The Snitch is armed and watching... (Ctrl+C to stop){Style.RESET_ALL}")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print(f"\n{Fore.RED}[X] Stopping.{Style.RESET_ALL}")
    
    observer.join()