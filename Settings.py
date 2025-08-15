import os
import json
import tkinter.filedialog

class Settings:
    def __init__(self):
        self.__filePath = "Music Downloader Settings.json"
        self.__savePath = "D:/Downloads"
        self.__preferences = {}
        self.loadSavePath()

    def getSavePath(self):
        return self.__savePath

    def loadSavePath(self):
        if os.path.exists(self.__filePath):
            with open(self.__filePath, "r") as file:
                data = json.load(file)
                self.__savePath = data.get("savePath", self.__savePath)
        else:
            self.__saveSavePath()

    def saveSavePath(self):
        with open(self.__filePath, "w") as file:
            json.dump({"savePath": self.__savePath}, file)

    def editDownloadDestination(self):
        new_path = tkinter.filedialog.askdirectory(title="Select Download Destination")
        if new_path:
            self.__savePath = new_path
            self.saveSavePath()
            print(f"Download destination changed to: {self.__savePath}")

    # def getPreferences(self):
    #     return self.__preferences
    
    # def setDownloadType(self,downloadType):
    #     self.__preferences["downloadType"] = downloadType
    #     self.savePreferences()
    
    # def savePreferences(self):
    #     with open(self.__filePath, "a") as file:
    #         json.dump({"preferences": self.__preferences}, file)

settings = Settings()