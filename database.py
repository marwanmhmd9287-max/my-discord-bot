
import aiosqlite

DATABASE = "nvx_system.db"


async def init_db():
    async with aiosqlite.connect(DATABASE) as db:

        await db.execute("""
            CREATE TABLE IF NOT EXISTS warnings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                guild_id INTEGER NOT NULL,
                user_id INTEGER NOT NULL,
                moderator_id INTEGER NOT NULL,
                reason TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        await db.execute("""
            CREATE TABLE IF NOT EXISTS guild_settings (
                guild_id INTEGER PRIMARY KEY,
                welcome_channel INTEGER,
                log_channel INTEGER,
                mod_role INTEGER
            )
        """)

        await db.commit()


async def add_warning(guild_id, user_id, moderator_id, reason):
    async with aiosqlite.connect(DATABASE) as db:
        await db.execute("""
            INSERT INTO warnings
            (guild_id, user_id, moderator_id, reason)
            VALUES (?, ?, ?, ?)
        """, (guild_id, user_id, moderator_id, reason))

        await db.commit()


async def get_warnings(guild_id, user_id):
    async with aiosqlite.connect(DATABASE) as db:
        cursor = await db.execute("""
            SELECT id, moderator_id, reason, created_at
            FROM warnings
            WHERE guild_id = ? AND user_id = ?
            ORDER BY id DESC
        """, (guild_id, user_id))

        return await cursor.fetchall()


async def clear_warnings(guild_id, user_id):
    async with aiosqlite.connect(DATABASE) as db:
        await db.execute("""
            DELETE FROM warnings
            WHERE guild_id = ? AND user_id = ?
        """, (guild_id, user_id))

        await db.commit()
