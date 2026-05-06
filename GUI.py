import tkinter
import customtkinter
from PIL import Image
import subprocess
import os
from pathlib import Path

#---------------------------------------------------------------
# If not running on startup maybe perms issue
#ls -l /media/pi
#sudo chmod -R 777 /media/pi
#---------------------------------------------------------------

def filecleanse():
    try:
        usb_path = "/media/pi"
        if (os.path.exists(usb_path)):
            usb_folder = os.listdir(usb_path)
            open(usb_path+"/"+usb_folder[0])


    except PermissionError as e:
        foldertoclear = os.listdir("/media/pi")
        print(usb_folder[0])
        file_path = usb_path+"/'"+usb_folder[0]+"'"
        print(file_path)
        os.system(f"sudo rm -r {file_path}")
        print("here1")

    except IsADirectoryError as e:
        pass

    except IndexError as e:
        pass


def scan_usb():
    usb_path = "/media/pi"
    retlist = []
    movielist = []
    print(os.path.exists(usb_path))
    if (os.path.exists(usb_path)):
        usb_folder = os.listdir(usb_path)
        print(usb_folder)
        if(usb_folder):
            usb_path = usb_path + "/" + usb_folder[0]
            print(usb_path)
            usb_folder = os.listdir(usb_path)
            retlist.append(usb_path+"/")

            picture_name = None
            movie_name = None
            for file in usb_folder:
                filename = Path(file)
                if filename.suffix.lower() == '.jpeg' or filename.suffix == '.png' or filename.suffix == '.jpg':
                    suffix = filename.suffix.lower()
                    picture_name = str(file)
                    for doc in usb_folder:
                        docfile = Path(doc)
                        if filename.stem in doc and docfile.suffix != suffix:
                            movie_name = str(doc)
                            movielist.append((picture_name, movie_name))

                    if movie_name == None:
                        picture_name = None
        else:
            print("No HardDrive Inserted")
    retlist.append(movielist)
    return retlist

#Adding UI Elements
def refresh(usb_path, movielist):
    try:
        # 1st movie
        if 1> len(movielist):
            imagevar1 = 'images/alien.png'
            movie1 = ''
        else:
            imagevar1 = usb_path +movielist[0][0]
            movie1 = usb_path +movielist[0][1]

        image1 = customtkinter.CTkImage(dark_image=Image.open(imagevar1), size=(345, 500))
        label1 = customtkinter.CTkLabel(app, text="", image=image1)
        label1.grid(row=0, column=0, padx=20, pady=20)
        label1.bind("<Button-1>", lambda e:subprocess.run(["python", "mpv_control.py", movie1]))


        # 2nd movie
        if 2> len(movielist):
            imagevar2 = 'images/alien.png'
            movie2 = ''
        else:
            imagevar2 = usb_path +movielist[1][0]
            movie2 = usb_path +movielist[1][1]

        image2 = customtkinter.CTkImage(dark_image=Image.open(imagevar2), size=(345, 500))
        label2 = customtkinter.CTkLabel(app, text="", image=image2)
        label2.grid(row=1, column=0, padx=20, pady=10)
        label2.bind("<Button-1>", lambda e:subprocess.run(["python", "mpv_control.py", movie2]))

        # 3rd Movie
        if 3> len(movielist):
            imagevar3 = 'images/alien.png'
            movie3 = ''
        else:
            imagevar3 = usb_path +movielist[2][0]
            movie3 = usb_path +movielist[2][1]

        image3 = customtkinter.CTkImage(dark_image=Image.open(imagevar3), size=(345, 500))
        label3 = customtkinter.CTkLabel(app, text="", image=image3)
        label3.grid(row=0, column=1, padx=20, pady=20)
        label3.bind("<Button-1>", lambda e:subprocess.run(["python", "mpv_control.py", movie3]))

        # 4th Movie
        if 4> len(movielist):
            imagevar4 = 'images/alien.png'
            movie4 = ''
        else:
            imagevar4 = usb_path +movielist[3][0]
            movie4 = usb_path +movielist[3][1]

        image4 = customtkinter.CTkImage(dark_image=Image.open(imagevar4), size=(345, 500))
        label4 = customtkinter.CTkLabel(app, text="", image=image4)
        label4.grid(row=1, column=1, padx=20, pady=10)
        label4.bind("<Button-1>", lambda e:subprocess.run(["python", "mpv_control.py", movie4]))

        # 5th Movie
        if 5> len(movielist):
            imagevar5 = 'images/alien.png'
            movie5 = ''
        else:
            imagevar5 = usb_path +movielist[1][0]
            movie5 = usb_path +movielist[1][1]

        image5 = customtkinter.CTkImage(dark_image=Image.open(imagevar5), size=(345, 500))
        label5 = customtkinter.CTkLabel(app, text="", image=image5)
        label5.grid(row=0, column=2, padx=20, pady=10)
        label5.bind("<Button-1>", lambda e:subprocess.run(["python", "mpv_control.py", movie5]))

        # 6th Movie not
        if 6> len(movielist):
            imagevar6 = 'images/alien.png'
            movie6 = ''
        else:
            imagevar6 = usb_path +movielist[1][0]
            movie6 = usb_path +movielist[1][1]

        image6 = customtkinter.CTkImage(dark_image=Image.open(imagevar6), size=(345, 500))
        label6 = customtkinter.CTkLabel(app, text="", image=image6)
        label6.grid(row=1, column=2, padx=20, pady=10)
        label6.bind("<Button-1>", lambda e:subprocess.run(["python", "mpv_control.py", movie6]))

        # 7th Movie
        if 7> len(movielist):
            imagevar7 = 'images/alien.png'
            movie7 = ''
        else:
            imagevar7 = usb_path +movielist[1][0]
            movie7 = usb_path +movielist[1][1]

        image7 = customtkinter.CTkImage(dark_image=Image.open(imagevar7), size=(345, 500))
        label7 = customtkinter.CTkLabel(app, text="", image=image7)
        label7.grid(row=0, column=3, padx=20, pady=10)
        label7.bind("<Button-1>", lambda e:subprocess.run(["python", "mpv_control.py", movie7]))

        # 8th Movie
        if 8> len(movielist):
            imagevar8 = 'images/alien.png'
            movie8 = ''
        else:
            imagevar8 = usb_path +movielist[1][0]
            movie8 = usb_path +movielist[1][1]

        image8 = customtkinter.CTkImage(dark_image=Image.open(imagevar8), size=(345, 500))
        label8 = customtkinter.CTkLabel(app, text="", image=image8)
        label8.grid(row=1, column=3, padx=20, pady=10)
        label8.bind("<Button-1>", lambda e:subprocess.run(["python", "mpv_control.py", movie8]))

        # 9th Movie
        if 9> len(movielist):
            imagevar9 = 'images/alien.png'
            movie9 = ''
        else:
            imagevar9 = usb_path +movielist[1][0]
            movie9 = usb_path +movielist[1][1]

        image9 = customtkinter.CTkImage(dark_image=Image.open(imagevar9), size=(345, 500))
        label9 = customtkinter.CTkLabel(app, text="", image=image9)
        label9.grid(row=0, column=4, padx=20, pady=10)
        label9.bind("<Button-1>", lambda e:subprocess.run(["python", "mpv_control.py", movie9]))

        # 10th Movie
        if 10> len(movielist):
            imagevar10 = 'images/alien.png'
            movie10 = ''
        else:
            imagevar10 = usb_path +movielist[1][0]
            movie10 = usb_path +movielist[1][1]

        image10 = customtkinter.CTkImage(dark_image=Image.open(imagevar10), size=(345, 500))
        label10 = customtkinter.CTkLabel(app, text="", image=image10)
        label10.grid(row=1, column=4, padx=20, pady=10)
        label10.bind("<Button-1>", lambda e:subprocess.run(["python", "mpv_control.py", movie10]))

    except FileNotFoundError as e:
        title = customtkinter.CTkLabel(app, text="Movies Not Available")
        title.pack(padx=10, pady=10)
        print(e)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

#---------------------------------------------------------------
import logging

# Configure the logger
logging.basicConfig(filename='error.log', level=logging.ERROR)

try:
    # Code that might raise an exception
    filecleanse()
except Exception as e:
    # Log the error message
    logging.error(f"An error occurred: {e}")
#---------------------------------------------------------------
    
filecleanse()
#Run app

#System Settings
customtkinter.set_appearance_mode("dark") #another option is "system"
customtkinter.set_default_color_theme("blue")

#our app frame
app = customtkinter.CTk()
app.attributes('-fullscreen', True)

# Function to toggle fullscreen
def toggle_fullscreen(event=None):
    app.attributes("-fullscreen", not app.attributes("-fullscreen"))

app.bind("<Escape>", toggle_fullscreen)
app.title("Movie player")

import pyudev
import time
import threading
import queue

usb_event_queue = queue.Queue()

# USB monitoring thread
def usb_monitor_thread():
    context = pyudev.Context()
    monitor = pyudev.Monitor.from_netlink(context)
    monitor.filter_by(subsystem='usb')
    while True:
        device = monitor.poll()
        if device is None:
            print("here2")
            break

        if device.action == 'add':
            time.sleep(1.5)
            print('USB device inserted:', device.get('ID_VENDOR_ID'), device.get('ID_MODEL_ID'))
            usb_event_queue.put('add')  # Put event in queue for the main thread
        elif device.action == 'remove':
            print('USB device removed:', device.get('ID_VENDOR_ID'), device.get('ID_MODEL_ID'))
            usb_event_queue.put('remove')  # Put event in queue for the main thread

# Function to handle USB events and refresh the app
def handle_usb_events():
    while True:
        event = usb_event_queue.get()  # This will block until an event is available

        # Perform actions based on the event (add/remove USB)
        if event == 'add' or event == 'remove':
            retlist = scan_usb()  # Re-scan USB devices
            print(retlist)
            if len(retlist) > 1:
                refresh(retlist[0], retlist[1])  # Refresh the UI

def on_start():
    retlist = scan_usb()
    if len(retlist) > 1:
        refresh(retlist[0], retlist[1])

start_thread = threading.Thread(target=on_start(), daemon=True)
start_thread.start()

# Start the USB monitor thread
usb_thread = threading.Thread(target=usb_monitor_thread, daemon=True)
usb_thread.start()
# Start handling USB events in the main app thread
handle_usb_events_thread = threading.Thread(target=handle_usb_events, daemon=True)
handle_usb_events_thread.start()

# Start the customtkinter app
app.mainloop()