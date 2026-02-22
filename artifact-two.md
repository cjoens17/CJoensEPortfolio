---
layout: default
title: Artifact Two - Item Frequency C++ Program
---
<div style="text-align: center; margin: 20px 0;">
  <a href="/Cody-Joens-ePortfolio/assets/enhanced_itemtracker.jpg" target="_blank" rel="noopener noreferrer">
    <img src="/Cody-Joens-ePortfolio/assets/enhanced_itemtracker.jpg" 
         alt="Click to view full size" 
         style="width: 100%; max-width: 800px; height: auto; border: 1px solid #ddd; border-radius: 4px;">
  </a>
  <p style="font-size: 0.8em; color: #888;">(Click image to view full size in new tab)</p>
</div>

# Artifact Two: Item Frequency C++ Program

The artifact that I have selected for enhancement in the Data Structures and Algorithms category is a C++ program that analyzes a text record from a grocery store and allows the user to generate lists and histograms of the items and their frequencies.  The idea is that as items are sold at a grocery store, the item name is then added to the text record.  This program allows the user to easily compile and sort these items and their frequencies.  This was created as a project in CS-210: Programming Languages in early 2024.  This was one of my earliest C++ courses in my education.  C++ has grown to be one of my preferred programming languages since, and I was happy to revisit old code.

As I mentioned, this artifact was one of my earlier C++ programs in my Computer Science degree.  I have since sharpened my skills in C++ programming and was excited to revisit this code, adding sufficient comments and reworking functionality.  A major change that I made, while not necessarily related directly to Data Structures and Algorithms, was modularizing this application – sorting functionality into a header file, an implementation file, and a main file to adhere to best practices.  This project stood out to me as it was one of the earlier C++ data structure assignments that I had worked on.  The program consists of a few elements that showcase well-rounded programming abilities such as handling input and output files, data structures for holding information, opportunities for validation, and an interactive user menu.  The program provided me an opportunity to utilize a more efficient data structure for single item querying, as well as an opportunity to implement new sort algorithms – greatly aligning with the Data Structures and Algorithms category.  I improved the artifact by modularizing it, enhancing file and input validation to prevent breaks, and adding new functionality.

My enhancement of this artifact allowed me to meet the course outcomes that I was expecting.  My comprehensive comments surrounding the functionality demonstrate my ability to develop professional-quality written communications that are coherent and technically sound.  All functionality is well-commented, allowing other developers to easily understand what each line of code does in the event that it needs to be modified.  This also contributes to the course outcome of building collaborative environments.  By replacing the primary data structure in this program, I effectively optimized the single search from O(Log N) to O(1).  This provides the the quickest responsiveness for all individual searches by eliminating the need to traverse the search tree with each unique item search.  This supports scalability, supporting larger data sets without slowing down search time.  I also implemented a secondary data structure that supports enhanced end-user functionality, only calling when appropriate.  This additional functionality introduced new sort algorithms, each optimized to support their designated function.  This demonstrates my ability to mana tradeoffges involved in design choices and solving problems using algorithmic principles.  I utilize various C++ resources such as fstream, iomanip, cctype, and others to support the program’s functionality – supporting the course outcome of using well-founded techniques and tools in computing practices.  Additionally, by moving from a single main program loop to defining my program functionality in a modularized header, implementation, and main file, I adhered to best practices and created a clean and scalable program.  This change, along with my new validation loops, support the course outcome of developing a security mindset, mitigating design flaws, and ensuring privacy and security of data and resources.

Revisiting and modifying this artifact was a very rewarding experience.  It has been two years since I last visited this program.  I have worked on many C++ programs since and had a lot of new techniques to contribute.  When reviewing this enhancement during my artifact selection, I was able to easily identify changes that I wished to make.  I was able to incorporate these changes successfully and feel that I enhanced the program in-line with the category requirements.  I really enjoyed breaking the program down from a single main file, something that I remember thinking was too much effort in my original development.  This object oriented programming approach enhances the program's interoperability, scalability, and security.  This was a satisfying change and tremendously benefits the program design.  By utilizing a new data structure, I optimized the individual search – which would be especially noticeable if the input scaled to be a massive list.  I understood that the new data structure, a hash table, came with limitations, such as being unordered.  This would impact sorting, which I desired to implement.  Due to this, I added a secondary data structure to be utilized when the user desires to sort the data.  This insight demonstrates my understanding of data structures and optimization.  Overall this simple C++ program was transformed to provide new value to the client and support future growth and complexity.

---
# Links to files in Repository
* [Original Artifact Two](https://github.com/cjoens17/Cody-Joens-ePortfolio/tree/main/Artifact---Data-Structures-Algorithms/Original_Artifact-February_2024)
* [Enhanced Artifact Two](https://github.com/cjoens17/Cody-Joens-ePortfolio/tree/main/Artifact---Data-Structures-Algorithms/Enhanced_Artifact-January_2026 )

---
# ePortfolio Navigation
* [Return to ePortfolio Home](./)
* [Artifact Code Review and Refinement Plan](./code-review.md)
* [Artifact One: Animal Shelter Outcomes Dashboard](./artifact-one.md)