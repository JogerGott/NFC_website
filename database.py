"""
Database setup and helper functions for LinkPage MVP
"""
import sqlite3
import os

DATABASE_PATH = 'instance/ascentpage.db'

def init_db():
    """Initialize the database with required tables"""
    # Create instance directory if it doesn't exist
    os.makedirs('instance', exist_ok=True)
    
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
# ==============================================================================    
#                    CREATE USERS TABLE
# ==============================================================================
    cursor.execute(''' 
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            unique_id TEXT UNIQUE NOT NULL,  -- Para NFC: ej. "nfc-a1b2c3"
            display_name TEXT NOT NULL,
            bio TEXT,
            profile_picture TEXT,
            is_active BOOLEAN DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

# ==============================================================================    
#                    CREATE NFC_TAGS
# ==============================================================================
    cursor.execute(''' 
        CREATE TABLE IF NOT EXISTS nfc_tags (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tag_uid TEXT UNIQUE NOT NULL,     -- UID del chip NTAG215
            user_id INTEGER,
            is_active BOOLEAN DEFAULT 1,
            assigned_at TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    ''')
    
# ==============================================================================    
#                    CREATE SOCIAL LINKS
# ==============================================================================
    cursor.execute(''' 
        CREATE TABLE IF NOT EXISTS social_links (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            platform TEXT NOT NULL,
            url TEXT NOT NULL,
            display_order INTEGER DEFAULT 0,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )              
    
    ''')
    
# ==============================================================================    
#                    CREATE CUSTOM BUTTONS
# ==============================================================================
    cursor.execute(''' 
        CREATE TABLE IN NOT EXISTS custom_buttons (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            url TEXT NOT NULL,
            image_url TEXT,
            display_order INTEGER DEFAULT 0,
            FOREIGN KEY (user_id) REFERENCES users(id)  
        )
    ''')
    
# ==============================================================================    
#                           CREATE PORTFOLIO
# ==============================================================================
    cursor.execute(''' 
        CREATE TABLE IF NOT EXISTS portfolio_images (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            image_url TEXT NOT NULL,
            caption TEXT,
            display_order INTEGER DEFAULT 0,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    ''')

# ==============================================================================    
#                           CREATE ANALYTICS
# ==============================================================================
    cursor.execute(''' 
        CREATE TABLE IF NOT EXIST analytics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            visit_type TEXT,  -- 'nfc', 'direct', 'qr'
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        ip_address TEXT,
        user_agent TEXT,
      FOREIGN KEY (user_id) REFERENCES users(id)
        ) 
    ''')

    conn.commit()
    conn.close()
    print("Database initialized successfully!")


def seed_sample_data():
    """Add sample data for testing (optional)"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    # Check if profile already exists
    cursor.execute('SELECT COUNT(*) FROM profile')
    if cursor.fetchone()[0] == 0:
        # Add sample profile
        cursor.execute('''
            INSERT INTO profile (username, display_name, bio, profile_picture)
            VALUES (?, ?, ?, ?)
        ''', ('johndoe', 'John Doe', 'Designer & Developer | Building cool stuff', None))
        
        # Add sample social links
        social_links = [
            ('Instagram', 'https://instagram.com/johndoe', 1),
            ('Twitter', 'https://twitter.com/johndoe', 2),
            ('LinkedIn', 'https://linkedin.com/in/johndoe', 3),
            ('GitHub', 'https://github.com/johndoe', 4),
        ]
        cursor.executemany('''
            INSERT INTO social_links (platform, url, display_order)
            VALUES (?, ?, ?)
        ''', social_links)
        
        # Add sample custom buttons
        custom_buttons = [
            ('My Portfolio Website', 'https://example.com/portfolio', None, 1),
            ('Book a Consultation', 'https://calendly.com/johndoe', None, 2),
            ('Buy Me a Coffee', 'https://buymeacoffee.com/johndoe', None, 3),
        ]
        cursor.executemany('''
            INSERT INTO custom_buttons (title, url, image_url, display_order)
            VALUES (?, ?, ?, ?)
        ''', custom_buttons)
        
        print("Sample data added!")
    
    conn.commit()
    conn.close()


def get_profile_data(username):
    """Fetch all profile data for a given username"""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row  # Return rows as dictionaries
    cursor = conn.cursor()
    
    # Get profile info
    cursor.execute('SELECT * FROM profile WHERE username = ?', (username,))
    profile = cursor.fetchone()
    
    if not profile:
        conn.close()
        return None
    
    # Get social links (ordered)
    cursor.execute('SELECT * FROM social_links ORDER BY display_order')
    social_links = cursor.fetchall()
    
    # Get custom buttons (ordered)
    cursor.execute('SELECT * FROM custom_buttons ORDER BY display_order')
    custom_buttons = cursor.fetchall()
    
    # Get portfolio images (ordered)
    cursor.execute('SELECT * FROM portfolio_images ORDER BY display_order')
    portfolio_images = cursor.fetchall()
    
    conn.close()
    
    return {
        'profile': dict(profile),
        'social_links': [dict(row) for row in social_links],
        'custom_buttons': [dict(row) for row in custom_buttons],
        'portfolio_images': [dict(row) for row in portfolio_images]
    }




if __name__ == '__main__':
    # Run this file directly to initialize the database
    init_db()
    seed_sample_data()