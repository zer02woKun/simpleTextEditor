import sys
from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import QMainWindow, QApplication, QMenuBar, QFileDialog, QFontDialog
from PySide6.QtCore import QFile
from PySide6.QtGui import QFont



class MainWindow:
    def __init__(self):
        self.loadUi()
        
        self.defaultTitle: str = "Untitled"
        self.currentFile: str = self.defaultTitle
        self.ui.setWindowTitle(self.defaultTitle)

    def createNewFile(self) -> None:
        self.ui.setWindowTitle(self.defaultTitle)
        self.currentFile = self.defaultTitle
        self.ui.textEdit.clear()
        print("new file created")

    def openFile(self) -> None:
        fileName = QFileDialog.getOpenFileName(self.ui, "Open Text File", "C:/Users", "Text Files(*.txt)")
        self.currentFile = fileName[0]
        self.ui.setWindowTitle(fileName[0])

        if fileName[0] != "" and fileName[1] == "Text Files(*.txt)":
            with open(fileName[0], 'r') as f:
                fileText = f.read()
                self.ui.textEdit.setText(fileText)
        else: return
        
    def saveFile(self) -> None:
        contents: str = self.ui.textEdit.toPlainText()

        if self.currentFile != self.defaultTitle:
            with open(self.currentFile,'w') as f:
                f.write(contents)
        else:
            self.saveFileAs(contents)

    def saveFileAs(self, contents) -> None:
        saveAsFile = QFileDialog.getSaveFileName(self.ui, "Save as", "C:/Users", "Text Files(*.txt)")
        self.currentFile = saveAsFile[0]
        if saveAsFile[0] != "":
            with open(saveAsFile[0], 'w') as f:
                f.write(contents)

    def undoOperation(self) -> None:
        self.ui.textEdit.undo()

    def changeFont(self) -> None:
        ok, font = QFontDialog.getFont(self.ui)

        if ok:
            self.ui.textEdit.setFont(font)





    def loadUi(self) -> None:
        uiFileName = "UI.ui"
        uiFile = QFile(uiFileName)
        uiFile.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.ui = loader.load(uiFile)
        uiFile.close()


        self.ui.actionNew.triggered.connect(self.createNewFile)
        self.ui.actionOpen.triggered.connect(self.openFile)
        self.ui.actionSave.triggered.connect(self.saveFile)
        self.ui.actionSave_as.triggered.connect(self.saveFileAs)
        self.ui.actionUndo.triggered.connect(self.undoOperation)
        self.ui.actionSet_font.triggered.connect(self.changeFont)
        
    def run(self) -> None:
        self.ui.show()



if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = MainWindow()
    window.run()
    sys.exit(app.exec())






















