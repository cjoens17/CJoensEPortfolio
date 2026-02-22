Cody Joens
Animal Shelter Outcomes interactive dashboard artifact from SNHU CS-340
Database deployed to MongoDB Atlas Cloud
Interactive Dashboard containerized using Docker

Dashboard displays contents of MongoDB in a data table
Dashboard features rescue type filters to modify data table, breed pie chart, and geolocation map
Dashboard features CRUD operator buttons to create, update, delete records 

***Prerequisites for running Dashboard***
Docker - Recipient must have Docker Desktop (https://www.docker.com/products/docker-desktop/) installed.
Network Access - Recipient must have network access. MongoDB Atlas has universal IP 0.0.0.0/0 whitelisted to allow easy sharing.

***Adding the .env***
The .env file that connects the app to the database has been removed for security.  Please contact me at codyjoens@gmail.com to request the .env file to complete the connection.  Once provided, ensure this .env file remains saved to the project root folder.

***Instructions to Run App***
1. Unzip the project
	- extract contents of AnimalShelterProject.zip to Desktop
2. Open terminal - open Terminal or Powershell and navigate to project directory
	- cd C:\Users\{your_name}\Desktop\AnimalShelterProject
	- OR right-click project directory and select Open Terminal
3. Verify Docker Desktop is running
	- Open Docker Desktop and verify running status
4. Build and Run application
	- Type the following in the Terminal: docker-compose up --build
5. Access the dashboard
	- In your browser, visit: http://localhost:8080/ or http://127.0.0.1/8080/
6. Close the application
	- Press Ctrl+C in Terminal
	- Next, type: docker-compose down

