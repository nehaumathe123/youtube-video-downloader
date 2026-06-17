from pytube import YouTube

# Take URL from user
video_url = input("Enter YouTube video URL: ")

try:
    yt = YouTube(video_url)

    # Get highest resolution stream
    stream = yt.streams.get_highest_resolution()

    print("Downloading video...")

    # Download video
    stream.download()

    print("Download completed successfully!")

except Exception as e:
    print("Error:", e)
