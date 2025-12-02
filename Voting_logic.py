# Eric Shepley 12/1/2025 Final project
import csv
from PyQt6.QtWidgets import *
import pathlib

from gui import *



class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self):
        """
        Creates the UI and links the buttons to the functions
        """
        super().__init__()
        self.ui = Ui_MainWindow()


        self.ui.setupUi(self)

        self.ui.ButtonVote.clicked.connect(self.vote)
        self.ui.ButtonVotingReport.clicked.connect(self.report)
        self.data_spot = 'votes.csv'


    def voter_check(self)-> str:
        """
        Checks the voter ID for acceptable input
        and if the voter has voted previously
        """
        voter = self.ui.Input_Voter_ID.text()
        if len(voter) != 4 or (voter.isdigit() == False):
            self.message_red()
            self.ui.MessageLabel.setText("Please enter a valid 4 digit voter ID")
            return None

        if self.check_path():

            with open(self.data_spot, 'r', newline='') as file:
                voted_ids = {row[0] for row in csv.reader(file)}
                if voter in voted_ids:
                    self.message_red()
                    self.ui.MessageLabel.setText("Voter has already voted")
                    return None
        return voter
    def check_path(self)->bool:
        """
        Checks if the file path exists
        """
        good_path = pathlib.Path(self.data_spot)
        if good_path.exists():
            return True
        else:
            return False
    def message_red(self)->None:
        """
        Sets the message label text to red: used in errors
        """
        self.ui.MessageLabel.setStyleSheet("color: red;")
    def message_green(self)->None:
        """
        Sets the message label text to green: used in success messages
        """
        self.ui.MessageLabel.setStyleSheet("color: green;")



    def clear_radio_buttons(self)->None:
        """
        Clears the radio buttons
        """
        self.ui.Input_John.setAutoExclusive(False)
        self.ui.Input_John.setChecked(False)
        self.ui.Input_John.setAutoExclusive(True)


        self.ui.Input_Jacob.setAutoExclusive(False)
        self.ui.Input_Jacob.setChecked(False)
        self.ui.Input_Jacob.setAutoExclusive(True)

        self.ui.Input_Bob.setAutoExclusive(False)
        self.ui.Input_Bob.setChecked(False)
        self.ui.Input_Bob.setAutoExclusive(True)

        self.ui.Input_Rebecca.setAutoExclusive(False)
        self.ui.Input_Rebecca.setChecked(False)
        self.ui.Input_Rebecca.setAutoExclusive(True)

        self.ui.Input_Jane.setAutoExclusive(False)
        self.ui.Input_Jane.setChecked(False)
        self.ui.Input_Jane.setAutoExclusive(True)

        self.ui.Input_Robert.setAutoExclusive(False)
        self.ui.Input_Robert.setChecked(False)
        self.ui.Input_Robert.setAutoExclusive(True)
    def vote(self)->None:
        """
        Calls voter_check then
        gets the correct vote from the gui
        writes the data to a csv file
        displays success message when complete
        """
        verified_voter = self.voter_check()
        if verified_voter == None:
            return
        else:
            if self.ui.Input_John.isChecked():
                data = [f'{verified_voter}','John']
                self.clear_radio_buttons()
            elif self.ui.Input_Jacob.isChecked():
                data = [f'{verified_voter}', 'Jacob']
                self.clear_radio_buttons()
                self.clear_radio_buttons()
            elif self.ui.Input_Robert.isChecked():
                data = [f'{verified_voter}', 'Robert']
                self.clear_radio_buttons()
                self.clear_radio_buttons()
            elif self.ui.Input_Bob.isChecked():
                data = [f'{verified_voter}', 'Bob']
                self.clear_radio_buttons()
                self.clear_radio_buttons()
            elif self.ui.Input_Rebecca.isChecked():
                data = [f'{verified_voter}', 'Rebecca']
                self.clear_radio_buttons()
                self.clear_radio_buttons()
            elif self.ui.Input_Jane.isChecked():
                data = [f'{verified_voter}', 'Jane']
                self.clear_radio_buttons()
                self.clear_radio_buttons()
            else:
                self.message_red()
                self.ui.MessageLabel.setText('Please select a option ')
                return
            if self.check_path():
                with open(self.data_spot,'a', newline='') as csvfile:
                    writer = csv.writer(csvfile)
                    writer.writerow(data)
                self.message_green()
                self.ui.MessageLabel.setText("Vote Recorded")
            else:
                with open(self.data_spot, 'a',newline='') as csvfile:
                    writer = csv.writer(csvfile)
                    writer.writerow(['Voter ID','Vote'])
                    writer.writerow(data)
                self.message_green()
                self.ui.MessageLabel.setText("Vote Recorded")
    def report(self)->None:
        """
        Reads from a csv file the current voting results and displays to user
        in case of csv file not existing, tells user no voting has occured yet
        """
        JohnVotes = 0
        JacobVotes = 0
        BobVotes = 0
        RebeccaVotes = 0
        JaneVotes = 0
        RobertVotes = 0
        if self.check_path():
            with open(self.data_spot,'r', newline='') as file:
                for row in csv.reader(file):
                    if row[1] == 'John':
                        JohnVotes += 1
                    elif row[1] == 'Jacob':
                        JacobVotes += 1
                    elif row[1] == 'Rebecca':
                        RebeccaVotes += 1
                    elif row[1] == 'Jane':
                        JaneVotes += 1
                    elif row[1] == 'Robert':
                        RobertVotes += 1
                    elif row[1] == 'Bob':
                        BobVotes += 1
            self.message_green()
            self.ui.MessageLabel.setText(f"Voting Report: John {JohnVotes}, Jacob {JacobVotes}, Jane {JaneVotes},"
                                  f"Robert {RobertVotes}, Bob {BobVotes}, Rebecca {RebeccaVotes}")
        else:
            self.message_red()
            self.ui.MessageLabel.setText("No Votes recorded yet")
            return

