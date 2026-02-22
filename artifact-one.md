---
layout: default
title: Artifact One - Animal Shelter Dashboard
---
<div style="text-align: center; margin: 20px 0;">
  <a href="/Cody-Joens-ePortfolio/assets/enhanced_dashboard.jpg" target="_blank" rel="noopener noreferrer">
    <img src="/Cody-Joens-ePortfolio/assets/enhanced_dashboard.jpg" 
         alt="Click to view full size" 
         style="width: 100%; max-width: 800px; height: auto; border: 1px solid #ddd; border-radius: 4px;">
  </a>
  <p style="font-size: 0.8em; color: #888;">(Click image to view full size in new tab)</p>
</div>

# Artifact One: Animal Shelter Outcomes Dashboard

The artifact that I have selected for enhancement in the Software Engineering and Design category is a data dashboard that utilizes MVC architecture to connect a user interface to a MongoDB database.  This was created as the final project for CS-340: Client Server Development in early 2025.  The client, Grazioso Salvare, provided a large csv file of animal shelter outcomes.  The goal was to load the csv to a MongoDB database, create a python controller that encapsulates the methods of connecting to the database as well as CRUD operations, and create a web-based dashboard using python and for displaying interactive tools.

This artifact has always been particularly meaningful to me.  Over the course of CS-340, I observed that I was exploring many interconnecting concepts to develop a rounded technical solution for the fictional client.  The variety of concepts set this course and this project apart from many of my other courses, which was a memorable experience.  The dashboard was intriguing and was something that I felt I could potentially reimagine and implement in my current career, so I had always planned on returning to perform enhancements.  This artifact was already more complex than much of my other coursework, with room still to grow and add functionality.  The artifact is a good representation of the Software Engineering and Design and Databases categories, with room to enhance to demonstrate knowledge and skills for both objectives.  To enhance the project, I migrated the MongoDB database from a local instance to the cloud, added mechanisms to support network connectivity and secure against the pitfalls that come it, added additional functionality to the dashboard and configured their design and interactivity, enhanced the existing CRUD functionality to support the cloud database interaction, implemented JSON schema validation to the MongoDB cloud database to ensure data quality and enforce structure and data type of items added to the database,and containerized the program using Docker.  I implemented new skills and tools that I have learned since my original time with this artifact, reworking the original code while enhancing the functionality to create a more robust solution for the client.

I met each of the course outcomes with my enhancements to this artifact, exceeding my original expectations.  The artifact has now become a shareable, living program which supports building collaborative environments and enabling diverse audiences to support decision making.  My code review and detailed documentation both in the form of comprehensive user instructions and inline commentary, support developing and delivering professional-quality communications that are coherent and technically sound.  I evaluated my existing, as well as designed new, computing solutions to solve a given problem using algorithmic principles and computer science practices and standards.  Migrating to a cloud-hosted database, creating a Docker container, and utilizing various Python packages as tools to create a functional solution for the client demonstrate my ability to use well-founded and innovative techniques, skills, and tools.  Adding retry decorators, sessions and logic to ensure ACID transactions now that there is added network connectivity, and securing sensitive credentials in an external file versus hardcoded strings supports the objective of developing a security mindset to expose potential vulnerabilities and mitigate design flaws.

Revisiting and modifying this artifact was a very rewarding experience.  I contributed a great deal of my new learning towards this enhancement, deploying unique new skills and tools that I was not aware of in my original time spent on this artifact.  When enhancing and modifying this artifact, I approached the artifact with a full overhaul mindset – incorporating both my Software Engineering and Design enhancements and Databases enhancements in tandem.  I spent a great deal of time researching techniques and refining my existing code, resolving limitations such as accounting for special characters in passwords that caused my dashboard to fail by using urllib.parse.quote, adding a retry decorator to my CRUD methods and using (*args, *kwargs) to create a flexibility with my methods, and gaining experience with MongoDB Atlas Cloud.  I was faced with many challenges, particularly surrounding adding the CRUD functionality to the dashboard and its interactivity with the data table.  To support this, I reworked the structure of the data table, incorporating logic to support multiple selections which directly support the added CRUD user functionality.  Additionally, I added logic to refresh the data table after successful actions to create a dynamic view.  The addition of these user tools and supportive table capability was a completely new enhancement, not proposed in the original scope.  There were CRUD methods in the model, however, they were not directly integrated into the dashboard.  By creating tools to utilize these methods, I transformed the dashboard from a simple static visualizer into a dynamic, interactive tool for the client.  

---
# Links to files in Repository
* [Original Artifact One](https://github.com/cjoens17/Cody-Joens-ePortfolio/tree/main/Artifact---Engineering-Databases/Original_Artifact-April_2024)
* [Enhanced Artifact One](https://github.com/cjoens17/Cody-Joens-ePortfolio/tree/main/Artifact---Engineering-Databases/Enhanced_Artifact-January_2026)


---
# ePortfolio Navigation
* [Return to ePortfolio Home](./)
* [Artifact Code Review and Refinement Plan](./code-review.md)
* [Artifact Two: Item Frequency C++ Program](./artifact-two.md)