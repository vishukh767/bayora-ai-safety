import os
import sqlite3

if os.path.exists("audit_ledger.db"):
    os.remove("audit_ledger.db")
    print("[+] Database wiped clean.")

from ledger import init_db
init_db()
print("[+] Fresh cryptographic Merkle ledger initialized ready for new runs!")