/*
Cody Joens
Header file for ItemTracker program

Revised January, 2026 - enhancements for ePortfolio and CS Capstone
Modularized application - broken from single Main.cpp to ItemTracker.h,
ItemTracker.cpp, and Main.cpp, revised original data structure from BST
to Hash Table for enhanced item lookup, introduced new sort methods,
introduced vector to support new sort methods as hash table is unordered,
introduced input validation, introduced input normalization
*/

#ifndef ITEM_TRACKER_H
#define ITEM_TRACKER_H

#include <string>  // allow string data type
#include <unordered_map>  // allow hash table data structure
#include <vector>  // allow vector

using namespace std;  // using standard library (no std::)

// Define ItemTracker class
class ItemTracker {
	// Declare private members of class
private:
	// Hash table for holding item list - gives O(1) lookup
	unordered_map<string, int> frequencyMap;

	// Vector to hold data for sorting not present in hash table
	vector<pair<string, int>> hashToVector() const;

	// Declare public functions of class
public:
	// Functions for file work
	bool fileExists(const string& filename);  // function to check if file exists, boolean data type
	void readInputFile(string filename);  // function to read input file
	void saveData(string filename);  // function to save data to backup file

	// Functions for menu tasks
	void displayAlphabetical(bool asHistogram);  // function to display list alphabetically with asHistogram toggle for reusability
	void displayDescending(bool asHistogram);  // function to display list in descending order with asHistogram toggle for reusability
	void searchItem();  // function to search individual item
};

#endif