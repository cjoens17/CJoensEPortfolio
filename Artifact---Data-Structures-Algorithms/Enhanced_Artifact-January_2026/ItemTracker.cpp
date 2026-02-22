/*
Cody Joens
Implementation file for ItemTracker program

Revised January, 2026 - enhancements for ePortfolio and CS Capstone
Modularized application - broken from single Main.cpp to ItemTracker.h,
ItemTracker.cpp, and Main.cpp, revised original data structure from BST
to Hash Table for enhanced item lookup, introduced new sort methods,
introduced vector to support new sort methods as hash table is unordered,
introduced input validation, introduced input normalization
*/

#include "ItemTracker.h"  // include header file
#include <iostream>  // input/output (cin/cout)
#include <fstream>  // allow reading/writing files
#include <filesystem>  // system leveloperations on files
#include <algorithm>  // include sort function
#include <iomanip>  // for set width for readability and consistency
#include <cctype>  // for tolower to convert data to lowercase

using namespace std;  // use standard library (no std::)
namespace fs = std::filesystem;  // alias for filesystem commands

// Sorting algorithm; sorts by frequency in descending order; in the event of tied frequencies, sort those alphabetically
bool compareByFrequency(const pair<string, int>& a, const pair<string, int>& b) {
	// If item frequencies are not equal
	if (a.second != b.second){
		// Return the higher count first (frequency DESC)
		return a.second > b.second;
		}
		// Return the items alphabetically ASC secondary
	return a.first < b.first;
}

// Function to check if file exists using filesystem exists 
bool ItemTracker::fileExists(const string& filename) {
	return fs::exists(filename);
}

// Function to read input file
void ItemTracker::readInputFile(string filename) {
	// Throw error if filename not found
	if (!fileExists(filename)) {
		// Output error message, clear buffer
		cerr << "Error: The file '" << filename << "' does not exist." << endl;
		return;
	}

	// Function to use input file
	ifstream inputFile(filename);
	// Throw error if filename is open
	if (!inputFile.is_open()) {
		// Output error message, clear buffer
		cerr << "Error: Could not open file: '" << filename << "'" << endl;
		return;
	}

	// Declare item variable
	string item;

	// Loop to add items to data structure
	while (inputFile >> item) {
		// Normalize input to assist with querying
		// Begin at first character and run for length of word
		for (int i = 0; i < item.length(); i++) {
			// Convert characters to lowercase
			item[i] = tolower(item[i]);
		}
		// Add item
		frequencyMap[item]++;
	}
	// Close input file when finished
	inputFile.close();
	// Display confirmation message, clear buffer
	cout << "Data successfully loaded from input file." << endl;
}

/* When items are added to the hash table, this gives quicker lookup,
however, the items are stored unsorted in the hash table. Here, I introduce
a vector that holds the items, sorted, to be used for menu sort commands */
vector<pair<string, int>> ItemTracker::hashToVector() const {
	// Move items from hash table to vector for sorting
	return vector<pair<string, int>>(frequencyMap.begin(), frequencyMap.end());
}

/* In the following display commands, I add a boolean asHistogram
to each function. This allows me to add a conditional loop to determine
how the functions should output, rather than write four separate functions */

// Function to display list alphabetically
void ItemTracker::displayAlphabetical(bool asHistogram) {
	// Call vector conversion for sorting
	auto data = hashToVector();
	// Sort by string in pair
	sort(data.begin(), data.end());

	// For each item
	for (const auto& entry : data) {
		// Output item using left alignment and 15 dedicated spaces for readability
		cout << left << setw(15) << entry.first << ": ";
		// If outputting as Histogram...
		if (asHistogram) {
			// Output histogram using '*' characters for second entry of pair (frequency), clear buffer
			cout << string(entry.second, '*') << endl;
			// If normal output...
		}
		else {
			// Output actual value of second entry of pair, clear buffer
			cout << entry.second << endl;
		}
	}
}

// Function to display list descending by frequency
void ItemTracker::displayDescending(bool asHistogram) {
	// call vector conversion for sorting
	auto data = hashToVector();
	// Sort by string in pair
	sort(data.begin(), data.end(), compareByFrequency);

	// For each item
	for (const auto& entry : data) {
		// Output item using left alignment and 15 dedicated spaces for readability
		cout << left << setw(15) << entry.first << ": ";
		// If outputting as Histogram...
		if (asHistogram) {
			// Output histogram using '*' characters for second entry of pair (frequency), clear buffer
			cout << string(entry.second, '*') << endl;
			// If normal output...
		}
		else {
			// Output actual value of second entry of pair, clear buffer
			cout << entry.second << endl;
		}
	}
}

// Function to save data to backup file
void ItemTracker::saveData(string filename) {
	// function to use output file
	ofstream outputFile(filename);
	// If unable to create backup file
	if (!outputFile) {
		// Output error message, clear buffer
		cerr << "Error: Unable to create backup file." << endl;
		return;
	}

	// For each item in map, save splitting pair into 'name' and 'count'
	for (const auto& [name, count] : frequencyMap) {
		// Save pairs to output file
		outputFile << name << " " << count << endl;
	}

	// If writing to output file fails
	if (outputFile.fail()) {
		// Output error message, clear buffer
		cerr << "Error: Unable to write data." << endl;
		// If successful...
	}
	else {
		// Output confirmation message, clear buffer
		cout << "Created backup file '" << filename << "'" << endl;
	}
	// Close output file
	outputFile.close();
}

// Function to search individual item
void ItemTracker::searchItem() {
	// Declare variable for user input
	string input;
	// Prompt user to input item
	cout << "Please enter the item to search: ";
	cin >> input;

	// Normalize input to assist with querying
	// Begin at first character and run for length of word
	for (int i = 0; i < input.length(); i++) {
		// Convert characters to lowercase
		input[i] = tolower(input[i]);
	}

	// If user item is found...
	if (frequencyMap.count(input)) {
		// Output user item frequency, clear buffer
		cout << input << " frequency: " << frequencyMap[input] << endl;
		// If user item not found...
	}
	else {
		// Output message, clear buffer
		cout << "'" << input << "' not found." << endl;
	}
}