import Downloader
from Settings import settings
import tkinter as tk
from tkinter import Checkbutton, Entry, Frame, IntVar, Label, Listbox, ttk

if __name__ == "__main__":

    def placeDownloadButton(itemID, columnName, downloadButton):
        tree.update_idletasks()
        bbox = tree.bbox(itemID, column=columnName)
        if bbox:
            x, y, width, height = bbox
            # abs_x = tree.winfo_rootx() + x
            # abs_y = tree.winfo_rooty() + y
            downloadButton.place(
                in_=tree, x=x + width // 2 - 40, y=y, width=80, height=20
            )

    def placeCheckBox(itemID, columnName, checkBox):
        tree.update_idletasks()
        bbox = tree.bbox(itemID, column=columnName)
        if bbox:
            x, y, width, height = bbox
            # abs_x = tree.winfo_rootx() + x
            # abs_y = tree.winfo_rooty() + y
            checkBox.place(in_=tree, x=x + width // 2 - 8, y=y, width=16, height=16)

    def placeAllCheckBox(checkButtons):
        for iid, cb in checkButtons["Audio"].items():
            placeCheckBox(iid, "Audio", cb)
        for iid, cb in checkButtons["Video"].items():
            placeCheckBox(iid, "Video", cb)

    def getUrl():
        url = linkEntry.get()
        if url:
            addSongEntry(url)
            linkEntry.delete(0, tk.END)

    def addSongEntry(url):
        print(f"Adding song: {url}")
        if len(tree.get_children()) > 0:

            iid = f"Row {len(tree.get_children()) + 1}"

            item = (
                len(tree.get_children()) + 1,
                Downloader.getSongTitle(url=url),
                "",
                "",
                url,
            )
        else:
            iid = "Row 1"
            item = (1, Downloader.getSongTitle(url=url), "", "", url)

        tree.insert("", tk.END, iid=iid, values=item)

        audioCheckButtonVar = IntVar()
        audioCheckButton = Checkbutton(
            root,
            text="",
            variable=audioCheckButtonVar,
            onvalue=1,
            offvalue=0,
            height=2,
            width=10,
            padx=0,
            pady=0,
            bd=0,
            highlightthickness=0,
            relief="flat",
        )

        checkVars["Audio"][iid] = audioCheckButtonVar
        checkButtons["Audio"][iid] = audioCheckButton

        videoCheckButtonVar = IntVar()
        videoCheckButton = Checkbutton(
            root,
            text="",
            variable=videoCheckButtonVar,
            onvalue=1,
            offvalue=0,
            height=2,
            width=10,
            padx=0,
            pady=0,
            bd=0,
            highlightthickness=0,
            relief="flat",
        )

        checkVars["Video"][iid] = videoCheckButtonVar
        checkButtons["Video"][iid] = videoCheckButton

        downloadButton = tk.Button(
            songListFrame,
            text="Download",
            command=lambda: Downloader.download(
                url=url,
                savePath=settings.getSavePath(),
                dType=[
                    "Audio" if checkVars["Audio"][iid].get() else "",
                    "Video" if checkVars["Video"][iid].get() else "",
                ],
                on_download=lambda title: downloadsList.insert(tk.END, title) if title not in downloadsList.get(0, tk.END) else None,
            ),
        )

        placeCheckBox(iid, "Audio", audioCheckButton)
        placeCheckBox(iid, "Video", videoCheckButton)
        placeDownloadButton(iid, "", downloadButton)

    root = tk.Tk()

    menuBar = tk.Menu(root)
    root.config(menu=menuBar)

    preferencesMenu = tk.Menu(menuBar, tearoff=0)
    # preferencesMenu.add_command()

    fileMenu = tk.Menu(menuBar, tearoff=0)
    fileMenu.add_command(
        label="Edit Download Destination", command=settings.editDownloadDestination
    )
    fileMenu.add_command(label="Exit", command=root.quit)

    menuBar.add_cascade(label="File", menu=fileMenu)
    menuBar.add_cascade(label="Preferences", menu=preferencesMenu)

    mainFrame = Frame(root)
    mainFrame.pack(padx=10, pady=10)

    songListFrame = Frame(mainFrame)
    songListFrame.grid(row=0, column=0, columnspan=2, padx=10, pady=10)

    downloadsFrame = Frame(mainFrame)
    downloadsFrame.grid(row=0, column=2, padx=10, pady=10)

    searchFrame = Frame(mainFrame)
    searchFrame.grid(row=1, column=0, columnspan=3, padx=10, pady=10)

    mainFrame.grid_columnconfigure(0, weight=1)
    mainFrame.grid_columnconfigure(1, weight=1)
    mainFrame.grid_columnconfigure(2, weight=1)

    downloadButton = tk.Button(
        songListFrame,
        text="Download Song",
        command=lambda: Downloader.download(
            url=tree.item(tree.selection())["values"][4],
            savePath=settings.getSavePath(),
            dType=[
                "Audio" if checkVars["Audio"][tree.selection()[0]].get() else "",
                "Video" if checkVars["Video"][tree.selection()[0]].get() else "",
            ],
            on_download=lambda title: downloadsList.insert(tk.END, title),
        ),
    )

    downloadAllButton = tk.Button(
        mainFrame,
        text="Download Selected Songs",
        command=lambda: Downloader.downloadMultiple(
            itemList=[
                (
                    tree.item(iid)["values"][4],
                    (
                        [
                            "Audio" if checkVars["Audio"][iid].get() else "",
                            "Video" if checkVars["Video"][iid].get() else "",
                        ]
                    ),
                )
                for iid in tree.get_children()
                if checkVars["Audio"][iid].get() or checkVars["Video"][iid].get()
            ],
            savePath=settings.getSavePath(),
            on_download=lambda title: downloadsList.insert(tk.END, title),
        ),
    )
    downloadAllButton.grid(row=2, column=0, columnspan=3, pady=10)

    downloadsLabel = Label(downloadsFrame, text="Downloaded")
    downloadsLabel.pack()

    downloadsList = Listbox(downloadsFrame)
    downloadsList.pack()

    linkText = Label(searchFrame, text="Link")
    linkText.pack(side=tk.LEFT)

    linkEntry = Entry(searchFrame)
    linkEntry.pack(side=tk.LEFT)

    addButton = tk.Button(searchFrame, text="Add", command=getUrl)
    addButton.pack(side=tk.RIGHT)

    columns = ("Number", "Song Title", "Audio", "Video", "URL", "")

    tree = ttk.Treeview(songListFrame, columns=columns, show="headings")

    for col in columns:
        if col == "URL":
            tree.heading(col, text="")
            tree.column(col, anchor=tk.CENTER, width=0, stretch=False)
        else:
            tree.heading(col, text=col)
            tree.column(col, anchor=tk.CENTER)

    tree.pack(pady=10, padx=10)

    checkVars = {}
    checkButtons = {}
    checkVars["Audio"] = {}
    checkVars["Video"] = {}
    checkButtons["Audio"] = {}
    checkButtons["Video"] = {}

    root.title("Music Downloader")
    root.mainloop()
