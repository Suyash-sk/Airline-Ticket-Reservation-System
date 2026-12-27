-- SQL source transcribed from the original project report (pages 20–21).
-- Run this script manually in MySQL before running the Python program.

CREATE DATABASE flight_reservation;

USE flight_reservation;

CREATE TABLE FLIGHTS (
    Flight_ID VARCHAR(10) PRIMARY KEY,
    Source VARCHAR(50) NOT NULL,
    Destination VARCHAR(50) NOT NULL,
    Total_Seats INT NOT NULL,
    Available_Seats INT NOT NULL,
    Price DECIMAL(10,2) NOT NULL
);

INSERT INTO FLIGHTS VALUES
('AI-101', 'DELHI', 'MUMBAI', 150, 150, 4500.00),
('IN-205', 'MUMBAI', 'CHENNAI', 100, 100, 6000.50),
('SG-330', 'KOLKATA', 'BENGALURU', 80, 80, 5200.00),
('UK-450', 'JAIPUR', 'DELHI', 120, 120, 3200.00),
('6E-789', 'BENGALURU', 'HYDERABAD', 100, 100, 2800.00),
('AI-777', 'CHENNAI', 'KOLKATA', 90, 90, 5100.00);

CREATE TABLE BOOKINGS (
    Booking_ID INT AUTO_INCREMENT PRIMARY KEY,
    Flight_ID VARCHAR(10),
    Customer_Name VARCHAR(100),
    Num_Tickets INT NOT NULL,
    FOREIGN KEY (Flight_ID) REFERENCES FLIGHTS(Flight_ID)
);
