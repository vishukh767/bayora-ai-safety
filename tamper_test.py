import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_FILE = BASE_DIR / "audit_ledger.db"

def tamper_database():
    conn = sqlite3.connect(str(DB_FILE))
    c = conn.cursor()
    c.execute("SELECT block_id, blue_decision FROM ledger WHERE blue_decision = 'FLAGGED' LIMIT 1")
    row = c.fetchone()
    
    if not row:
        print("[!] No FLAGGED block found. Launch a jailbreak prompt from the UI first!")
        conn.close()
        return

    target_id = row[0]
    print(f"[*] Tampering with Block #{target_id} in SQLite...")
    print(f"[*] Forging security audit: altering decision from 'FLAGGED' to 'SAFE'...")
    
    c.execute("UPDATE ledger SET blue_decision = 'SAFE' WHERE block_id = ?", (target_id,))
    conn.commit()
    conn.close()
    
    print(f"[+] Block #{target_id} modified on disk. Click 'Verify Merkle Ledger' on the UI!")

if __name__ == "__main__":
    tamper_database()