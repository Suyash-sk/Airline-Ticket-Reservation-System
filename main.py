import mysql.connector


# Prompt for MySQL password


sql_password = input(“Enter your MySQL password: “)


# Connect to MySQL


def connect_db():


  return mysql.connector.connect(


      host=”localhost”,


      user=”root”, # Change if using a different MySQL user


      password=sql_password,


      database=”flight_reservation”


  )


# View Available Flights


def display_flights():


  try:


      conn = connect_db()


      cursor = conn.cursor()

    cursor.execute(“SELECT * FROM FLIGHTS WHERE Available_Seats > 0”)


    flights = cursor.fetchall()


    conn.close()




    if not flights:


       print(“\n No flights currently available.”)


       return




    print(“\n--- AVAILABLE FLIGHTS ---“)


    print(“{:<10} {:<15} {:<15} {:<10} {:<10}”.format(“ID”, “Source”,

“Destination”, “Seats”, “Price (Rs.)”))


    print(“-“ * 60)


    for flight in flights:


       print(“{:<10} {:<15} {:<15} {:<10} {:<10.2f}”.format(flight[0], flight[1],

flight[2], flight[4], flight[5]))


    print(“-“ * 60)




  except mysql.connector.Error as e:

    print(f”Error viewing flights: {e}”)




# Book Ticket


def book_ticket():


  display_flights()


  flight_id = input(“Enter Flight ID to book: “).strip().upper()


  customer_name = input(“Enter your full name: “).strip()




  try:


    num_tickets = int(input(“Enter number of tickets to book: “))


    if num_tickets <= 0:


         print(“Invalid number of tickets.”)


         return


  except ValueError:


    print(“Invalid input for number of tickets.”)


    return




  try:

    conn = connect_db()


    cursor = conn.cursor()


    cursor.execute(“SELECT Available_Seats FROM FLIGHTS WHERE

Flight_ID = %s”, (flight_id,))


    result = cursor.fetchone()




    if result is None:


      print(f”\n Error: Flight ID ‘{flight_id}’ not found.”)


      conn.close()


      return




    available_seats = result[0]


    if available_seats < num_tickets:


      print(f”\n Booking Failed: Only {available_seats} seats available.”)


      conn.close()


      return

   cursor.execute(“INSERT INTO BOOKINGS (Flight_ID, Customer_Name,

Num_Tickets) VALUES (%s, %s, %s)”,


           (flight_id, customer_name, num_tickets))


   booking_id = cursor.lastrowid




   cursor.execute(“UPDATE FLIGHTS SET Available_Seats = %s WHERE

Flight_ID = %s”,


           (available_seats – num_tickets, flight_id))




   conn.commit()


   print(f”\n Booking Successful! Booking ID: {booking_id}”)


   conn.close()




  except mysql.connector.Error as e:


   print(f”Error during booking: {e}”)




# Cancel Booking


def cancel_booking():

 try:


   booking_id = int(input(“Enter your Booking ID to cancel: “))


 except ValueError:


   print(“Invalid input. Booking ID must be a number.”)


   return




 try:


   conn = connect_db()


   cursor = conn.cursor()


   cursor.execute(“SELECT Flight_ID, Num_Tickets FROM BOOKINGS

WHERE Booking_ID = %s”, (booking_id,))


   booking = cursor.fetchone()




   if not booking:


        print(f”\n Booking ID {booking_id} not found.”)


        conn.close()


        return

    flight_id, num_tickets = booking


    cursor.execute(“DELETE FROM BOOKINGS WHERE Booking_ID = %s”,

(booking_id,))


    cursor.execute(“UPDATE FLIGHTS SET Available_Seats = Available_Seats

+ %s WHERE Flight_ID = %s”,


            (num_tickets, flight_id))




    conn.commit()


    print(f”\n Booking {booking_id} cancelled successfully.”)


    conn.close()




  except mysql.connector.Error as e:


    print(f”Error during cancellation: {e}”)




# Print Ticket


def print_ticket():


  try:


    booking_id = int(input(“Enter your Booking ID to print ticket: “))

except ValueError:


  print(“Invalid input. Booking ID must be a number.”)


  return




try:


  conn = connect_db()


  cursor = conn.cursor()


  cursor.execute(‘’’


       SELECT B.Booking_ID, B.Customer_Name, B.Num_Tickets,


          F.Flight_ID, F.Source, F.Destination, F.Price


       FROM BOOKINGS B


       JOIN FLIGHTS F ON B.Flight_ID = F.Flight_ID


       WHERE B.Booking_ID = %s


  ‘’’, (booking_id,))


  ticket = cursor.fetchone()


  conn.close()




  if ticket:

         print(“\n--- TICKET DETAILS ---“)


         print(f”Booking ID : {ticket[0]}”)


         print(f”Passenger : {ticket[1]}”)


         print(f”Flight ID : {ticket[3]}”)


         print(f”From        : {ticket[4]}”)


         print(f”To        : {ticket[5]}”)


         print(f”Tickets      : {ticket[2]}”)


         print(f”Total Price : ₹{ticket[2] * ticket[6]:.2f}”)


    else:


         print(f”\n No ticket found for Booking ID {booking_id}.”)




  except mysql.connector.Error as e:


    print(f”Error retrieving ticket: {e}”)




# View Ticket Status


def view_ticket_status():


  try:


    booking_id = int(input(“Enter your Booking ID to check status: “))

except ValueError:


  print(“Invalid input. Booking ID must be a number.”)


  return




try:


  conn = connect_db()


  cursor = conn.cursor()


  cursor.execute(‘’’


       SELECT Booking_ID, Customer_Name, Flight_ID, Num_Tickets


       FROM BOOKINGS


       WHERE Booking_ID = %s


  ‘’’, (booking_id,))


  status = cursor.fetchone()


  conn.close()




  if status:


       print(“\n--- TICKET STATUS ---“)


       print(f”Booking ID : {status[0]}”)

     print(f”Passenger : {status[1]}”)


     print(f”Flight ID : {status[2]}”)


     print(f”Tickets Booked: {status[3]}”)


     print(“Status     : Confirmed”)


   else:


     print(f”\n No booking found for Booking ID {booking_id}.”)




 except mysql.connector.Error as e:


   print(f”Error checking ticket status: {e}”)




# Main Menu


def main_menu():


 while True:


   print(“\n--- FLIGHT RESERVATION SYSTEM ---“)


   print(“1. View Available Flights”)


   print(“2. Book a Ticket”)


   print(“3. Cancel a Booking”)


   print(“4. Print Ticket”)

print(“5. View Ticket Status”)


print(“6. Exit”)




choice = input(“Enter your choice (1-6): “)


if choice == ‘1’:


  display_flights()


elif choice == ‘2’:


  book_ticket()


elif choice == ‘3’:


  cancel_booking()


elif choice == ‘4’:


  print_ticket()


elif choice == ‘5’:


  view_ticket_status()


elif choice == ‘6’:


  print(“Thank you for using the system. Goodbye!”)


  break


else:

     print(“Invalid choice. Please enter a number between 1 and 6.”)




# Run the Program


if __name__ == “__main__”:


 main_menu()
