from database import get_connection




# Insert for contact page
def add_contact(name, email, message):

    conn = get_connection()

    cursor = conn.cursor()

    query = """
        INSERT INTO contacts (name, email, message)
        VALUES (%s, %s, %s)
    """

    values = (name, email, message)

    cursor.execute(query, values)

    conn.commit()

    inserted_id = cursor.lastrowid

    cursor.close()
    conn.close()

    return inserted_id



# Data Display
def get_all_contacts():

    conn = get_connection()

    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM contacts ORDER BY id DESC")

    contacts = cursor.fetchall()

    cursor.close()
    conn.close()

    return contacts




# Data delete
def delete_contact(contact_id):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM contacts WHERE id = %s", (contact_id,)
    )

    conn.commit()

    deleted_rows = cursor.rowcount

    cursor.close()
    conn.close()

    return deleted_rows



# data update
def update_contact(contact_id, name, email, message):

    conn = get_connection()

    cursor = conn.cursor()

    query = """
        UPDATE contacts
        SET name = %s, email = %s, message = %s
        WHERE id = %s
    """

    values = (name, email, message, contact_id)

    cursor.execute(query, values)

    conn.commit()

    updated_rows = cursor.rowcount

    cursor.close()
    conn.close()

    return updated_rows




# Verify admin login
def verify_admin(email, password):

    conn = get_connection()

    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT id, email, password
        FROM admin_users
        WHERE email = %s
        LIMIT 1
    """

    cursor.execute(query, (email,))

    admin = cursor.fetchone()

    cursor.close()
    conn.close()

    if admin and admin["password"] == password:
        return admin

    return None