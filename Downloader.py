import os
from pytubefix import YouTube
from pytubefix.cli import on_progress

def download(url, savePath, dType, on_download=None):
    print(dType)
    try:
        yt = YouTube(url, on_progress_callback=on_progress)

        if dType == []:
            print("No download type selected.")
            return
        else:
            if "Audio" in dType:
                ys = yt.streams.get_audio_only()
                ext = "m4a" if ys.subtype == "mp4" else ys.subtype 
                fileName = f"{yt.title}.{ext}"
                filePath = os.path.join(savePath, fileName)
                print(fileName, ys.subtype)
                if not isFileExists(filePath):
                    ys.download(output_path=savePath, filename=fileName)
                    print(f"Downloaded: {yt.title} Audio")
                    if on_download:
                        on_download(f"{yt.title}.{ys.subtype}")
                else:
                    print(f"File already exists: {fileName}")

            if "Video" in dType:
                ys = yt.streams.get_highest_resolution()
                fileName = f"{yt.title}.{ys.subtype}"
                filePath = os.path.join(savePath, fileName)
                print(fileName)
                if not isFileExists(filePath):
                    ys.download(output_path=savePath, filename=fileName)
                    print(f"Downloaded: {yt.title} Audio")
                    if on_download:
                        on_download(f"{yt.title}.{ys.subtype}")
                else:
                    print(f"File already exists: {fileName}")

    except Exception as e:
        print(f"Error Occured download: {e}")

def downloadMultiple(itemList, savePath, on_download=None):
    for link in itemList:
        download(link[0], savePath, link[1], on_download=on_download)


def getSongTitle(url):
    try:
        yt = YouTube(url)
        return yt.title
    except Exception as e:
        print(f"Error Occured Song Title: {e}")
        return None

def isFileExists(filePath):
    return os.path.exists(filePath)