/* Cody Joens
* Module 7 Project 3
* Purpose: Create a program that analyzes text records generated throughout
* the day.  Program will prompt user to input item and will return frequency of item. */

#include <iostream>
#include <fstream>
#include <map>
#include <vector>
#include <string>

using namespace std;

// Create class
class ItemTracker {
	// Private data members
private:
	map<string, int> frequencyMap;

	// Public data members
public:
	void readInputFile();  // Declare function to read input file
	void displayItemFrequency();  // Declare function to display item frequency
	void saveData();  // Declare function to save backup file
	string item;  // Declare item variable

	// Define function to read input file
	void readInputFile(string filename) {
		ifstream inputFile(filename);
		// Check if file opened successfully
		if (!inputFile.is_open()) {
			cerr << "Error opening file: " << filename << endl;
		}

		// Loop to map items from input file
		while (inputFile >> item) {
			frequencyMap[item]++;
		}
		// Close input file
		inputFile.close();
	}
	// Define function to display item frequency
	void displayItemFrequency(string item) {
		cout << "Total number of " << item << ": " << frequencyMap.at(item) << endl;
	}

	// Define function to display frequency of all items
	void displayAllFrequency() {
		for (auto entry : frequencyMap) {
			cout << entry.first << ": " << entry.second << endl;
		}
	}

	// Define function to display frequency of all items as a histogram
	void displayHistogram() {
		for (auto entry : frequencyMap) {
			cout << entry.first << " ";
			for (int number = 0; number < entry.second; ++number) {
				cout << "*";
			}
			cout << endl;
		}
	}

	// Function to save data to backup file
	void saveData(string filename) {
		ofstream outputFile(filename);
		// Error if output file fails
		if (!outputFile.is_open()) {
			cerr << "Error creating backup file: " << filename << endl;
		}
		for (auto entry : frequencyMap) {
			outputFile << entry.first << ": " << entry.second << endl;
		}
		// Close output file
		outputFile.close();
	}
};


// Main
int main() {
	ItemTracker tracker;  // Create instance of ItemTracker to use in main
	tracker.readInputFile("CS210_Project_Three_Input_File.txt");  // Use included input file
	tracker.saveData("frequency.dat"); // Save data to backup file

	int choice;  // Declare variable for user menu choice

	do {
		// Display user menu displaying possible selections
		cout << "\nFREQUENCY SEARCH MENU:" << endl;
		cout << "1. Search a specific item and display frequency" << endl;
		cout << "2. Display frequency of all items" << endl;
		cout << "3. Display frequency of all items as histogram" << endl;
		cout << "4. Exit Program\n" << endl;
		cout << "Please make a selection: ";  // Prompt user to make a selection
		cin >> choice;  // Get user input for menu selection
		cout << endl;

		// Switch statement to select code block to execute
		switch (choice) {
			// Define selection 1
		case 1: {
			string searchItem;  // Define variable for user input of item
			cout << "Please enter the item name: ";  // Prompt user to input item
			cin >> searchItem;  // Get user input of item
			tracker.displayItemFrequency(searchItem);  // Call item frequency function
			cout << endl;
			break;  // Return to menu
		}
			  // Define selection 2
		case 2: {
			tracker.displayAllFrequency();  // Call all frequency function
			cout << endl;
			break;  // Return to menu
		}
			  // Define selection 3
		case 3: {
			tracker.displayHistogram();  // Call frequency as histogram function
			cout << endl;
			break;  // Return to menu
		}
			  // Define selection 4
		case 4: {
			cout << "Exiting program.\n";
			break;
		}
			  // Error for invalid selection
		default:
			cout << "Please make a valid selection.\n";
		}
	} while (choice != 4);

	return 0;
} // main