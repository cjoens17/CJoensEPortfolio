/*
Cody Joens
Main file for ItemTracker program

Revised January, 2026 - enhancements for ePortfolio and CS Capstone
Modularized application - broken from single Main.cpp to ItemTracker.h,
ItemTracker.cpp, and Main.cpp, revised original data structure from BST
to Hash Table for enhanced item lookup, introduced new sort methods,
introduced vector to support new sort methods as hash table is unordered,
introduced input validation, introduced input normalization
*/

#include "ItemTracker.h"  // include header file
#include <iostream>  // input/output (cin/cout)

using namespace std;  // using standard library (no std::)

// Define Main functionality loop for program
int main() {
	ItemTracker tracker;  // instantiate ItemTracker object
	string inputFileName = "SalesData.txt";  // define expected input file name

	tracker.readInputFile(inputFileName);  // call readInputFile function, using previously defined name
	tracker.saveData("frequency.dat");  // call saveData function, declare output file name

	int choice = 0;  // initialize user choice for menu item selection

	// While loop for program menu; run as long as user doesn't select 6 (to exit)
	while (choice != 6) {
		cout << "\nITEM TRACKER MENU" << endl;
		cout << "1. SEARCH a specific item and display frequency" << endl;
		cout << "2. LIST all items, sorted by item alphabetically" << endl;
		cout << "3. HISTOGRAM of all items, sorted by item alphabetically" << endl;
		cout << "4. LIST all items, sorted by frequency (DESC)" << endl;
		cout << "5. HISTOGRAM of all items, sorted by frequency (DESC)" << endl;
		cout << "6. Exit" << endl;
		cout << "Enter the menu number to select a function: ";

		// Input validation
		if (!(cin >> choice)) {
			// Output error message, clear buffer
			cout << "Invalid input. Please enter the menu number." << endl;
			// Clear and clean input buffer
			cin.clear();
			cin.ignore(1000, '\n');
			// Continue in menu loop
			continue;
		}

		// Switch statement to select code block to execute
		switch (choice) {
		case 1: tracker.searchItem(); break;
		case 2: tracker.displayAlphabetical(false); break;
		case 3: tracker.displayAlphabetical(true); break;
		case 4: tracker.displayDescending(false); break;
		case 5: tracker.displayDescending(true); break;
		case 6: cout << "Exiting program..." << endl; break;
		default: cout << "Invalid selection." << endl;
		}
	}
	// Clean exit
	return 0;
}