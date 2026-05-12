import bcrypt

from src.database import conn, cursor

# ---------------------------------------------------
# REGISTER USER
# ---------------------------------------------------

def register_user(
    username,
    password,
    role="user"
):

    hashed = bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    )

    try:

        cursor.execute(
            """
            INSERT INTO users
            (username, password, role)
            VALUES (?, ?, ?)
            """,
            (
                username,
                hashed,
                role
            )
        )

        conn.commit()

        return True

    except:

        return False

# ---------------------------------------------------
# LOGIN USER
# ---------------------------------------------------

def login_user(
    username,
    password
):

    cursor.execute(
        """
        SELECT *
        FROM users
        WHERE username=?
        """,
        (username,)
    )

    user = cursor.fetchone()

    if user:

        # Check blocked status
        if user[4] == "blocked":

            return "blocked"

        stored_password = user[2]

        if bcrypt.checkpw(
            password.encode(),
            stored_password
        ):

            return {
                "username": user[1],
                "role": user[3]
            }

    return None