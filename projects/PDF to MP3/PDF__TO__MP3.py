import pyttsx3
import PyPDF2
from tkinter import filedialog
import os

location = filedialog.askopenfilename(filetypes=[("PDF Document", "*.pdf")])
if not location:
    print("No file selected, program exited")
    exit()

full_text = ""

try:
    with open(location, 'rb') as book:
        reader = PyPDF2.PdfReader(book)
        audio = pyttsx3.init()

        print('\nRecommended Speed ------> 115')
        set_speed = input('Please Enter Your Prefered Reading Speed --------> ')
        audio.setProperty('rate', int(set_speed))

        total_pages = len(reader.pages)
        print(f'\nFile Path: {location}')
        print(f'Total Number of Pages: {total_pages}\n')

        for page_idx in range(total_pages):
            page = reader.pages[page_idx]
            page_content = page.extract_text()
            full_text += page_content

        if not full_text.strip():
            print("Warning: This PDF is image-scanned version, no extractable embedded text, cannot generate audio!")
        else:
            print("Converting... \nPlease Wait....")
            audio.save_to_file(full_text, 'output.mp3')
            audio.runAndWait()
            print("Audio file output.mp3 generated successfully!")
            os.startfile("output.mp3")

except PyPDF2.errors.PdfReadError:
    print('\n---------> Cannot Read PDF <---------')
    print('Reason: PDF file is corrupted, encrypted or not a standard PDF file')
except ValueError:
    print("Input Error: Reading speed must be a valid integer number!")
except Exception as e:
    print(f"Program Runtime Exception: {str(e)}")