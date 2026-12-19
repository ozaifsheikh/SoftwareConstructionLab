import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import urllib.request
import threading
import os
from urllib.parse import urlsplit, unquote


# Function to select destination folder
def browse_folder():

    folder = filedialog.askdirectory()

    if folder:
        folder_entry.delete(0, tk.END)
        folder_entry.insert(0, folder)


# Function to update download progress
def update_progress(downloaded, total):

    if total > 0:

        percentage = (downloaded / total) * 100

        progress_bar["value"] = percentage

        status_label.config(
            text=f"Downloading... {percentage:.1f}%"
        )

    else:

        status_label.config(
            text=f"Downloaded {downloaded} bytes"
        )


# Function to perform actual downloading
def download_file(url, folder):

    try:
        # Extract filename from URL
        filename = os.path.basename(
            unquote(urlsplit(url).path)
        )

        if not filename:
            filename = "downloaded_file"

        # Create complete file path
        file_path = os.path.join(folder, filename)

        # Create download request
        request = urllib.request.Request(
            url,
            headers={"User-Agent": "FetchForge/1.0"}
        )

        # Open URL and download file
        with urllib.request.urlopen(request, timeout=30) as response:

            # Get total file size
            total = int(
                response.headers.get("Content-Length", 0)
            )

            downloaded = 0

            with open(file_path, "wb") as file:

                while True:

                    data = response.read(8192)

                    if not data:
                        break

                    file.write(data)

                    downloaded += len(data)

                    # Update progress on GUI thread
                    root.after(
                        0,
                        update_progress,
                        downloaded,
                        total
                    )

        # Update GUI after successful download
        root.after(
            0,
            download_success,
            file_path
        )

    except Exception as error:

        # Store error message
        error_message = str(error)

        # Update GUI with error message
        root.after(
            0,
            download_error,
            error_message
        )


# Function to start downloading
def start_download():

    url = url_entry.get().strip()
    folder = folder_entry.get().strip()

    # Validate URL
    if not url:
        messagebox.showwarning(
            "Missing URL",
            "Please enter the download URL."
        )
        return

    # Validate folder
    if not folder:
        messagebox.showwarning(
            "Missing Folder",
            "Please select a destination folder."
        )
        return

    # Validate URL format
    parsed_url = urlsplit(url)

    if parsed_url.scheme not in ("http", "https") or not parsed_url.netloc:
        messagebox.showerror(
            "Invalid URL",
            "Please enter a valid HTTP or HTTPS URL."
        )
        return

    # Validate destination folder
    if not os.path.isdir(folder):
        messagebox.showerror(
            "Invalid Folder",
            "The selected destination folder does not exist."
        )
        return

    # Reset progress bar
    progress_bar["value"] = 0

    # Disable button during download
    download_button.config(state="disabled")

    status_label.config(text="Downloading...")

    # Start download in background thread
    thread = threading.Thread(
        target=download_file,
        args=(url, folder),
        daemon=True
    )

    thread.start()


# Function called after successful download
def download_success(file_path):

    progress_bar["value"] = 100

    status_label.config(text="Download completed!")

    download_button.config(state="normal")

    messagebox.showinfo(
        "Success",
        f"File downloaded successfully!\n\nSaved at:\n{file_path}"
    )


# Function called if download fails
def download_error(error):

    progress_bar["value"] = 0

    status_label.config(text="Download failed.")

    download_button.config(state="normal")

    messagebox.showerror(
        "Download Error",
        f"Unable to download file.\n\nError: {error}"
    )


# Create main window
root = tk.Tk()

root.title("FetchForge - File Downloader")
root.geometry("550x400")
root.resizable(False, False)


# Application heading
heading = tk.Label(
    root,
    text="FetchForge File Downloader",
    font=("Arial", 18, "bold")
)

heading.pack(pady=20)


# URL section
tk.Label(
    root,
    text="Enter Download URL:"
).pack(anchor="w", padx=40)

url_entry = tk.Entry(root, width=65)
url_entry.pack(padx=40, pady=8)


# Destination folder section
tk.Label(
    root,
    text="Select Destination Folder:"
).pack(anchor="w", padx=40)

folder_frame = tk.Frame(root)
folder_frame.pack(padx=40, pady=8)

folder_entry = tk.Entry(folder_frame, width=48)
folder_entry.pack(side="left", padx=5)

browse_button = tk.Button(
    folder_frame,
    text="Browse",
    command=browse_folder
)

browse_button.pack(side="left")


# Download button
download_button = tk.Button(
    root,
    text="Download File",
    width=20,
    command=start_download
)

download_button.pack(pady=20)


# Status label
status_label = tk.Label(
    root,
    text="Ready",
    font=("Arial", 10)
)

status_label.pack(pady=5)


# Download progress bar
progress_bar = ttk.Progressbar(
    root,
    orient="horizontal",
    length=400,
    mode="determinate",
    maximum=100
)

progress_bar.pack(pady=10)


# Start application
root.mainloop()