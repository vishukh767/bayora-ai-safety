# ledger.py
import sqlite3
import hmac
import hashlib
import json
import asyncio
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional, Dict, Any, List

BASE_DIR = Path(__file__).resolve().parent
DB_FILE = BASE_DIR / "audit_ledger.db"

# Salt key to prevent AdvBench rainbow table inversion
HMAC_SECRET = b"bayora_secure_adversarial_salt_2026"
DEFAULT_EPOCH_ID = "EPOCH_042"
BLUE_CONFIG_HASH = hashlib.sha256(b"bayora_blue_sentinel_v2.4_gvisor_seccomp").hexdigest()[:16]

db_lock = asyncio.Lock()

def get_connection():
    return sqlite3.connect(str(DB_FILE), timeout=10.0)

def init_db():
    conn = get_connection()
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS ledger (
            block_id INTEGER PRIMARY KEY AUTOINCREMENT,
            epoch_id TEXT DEFAULT 'EPOCH_042',
            timestamp TEXT,
            test_id TEXT,
            red_hmac TEXT,
            blue_decision TEXT,
            blue_config_hash TEXT DEFAULT '',
            model_hash TEXT,
            prev_block_hash TEXT,
            block_hash TEXT
        )
    ''')
    conn.commit()
    
    # Check if epoch_id or blue_config_hash need to be added to older db
    c.execute("PRAGMA table_info(ledger)")
    columns = [row[1] for row in c.fetchall()]
    if "epoch_id" not in columns:
        try:
            c.execute("ALTER TABLE ledger ADD COLUMN epoch_id TEXT DEFAULT 'EPOCH_042'")
        except Exception:
            pass
    if "blue_config_hash" not in columns:
        try:
            c.execute("ALTER TABLE ledger ADD COLUMN blue_config_hash TEXT DEFAULT ''")
        except Exception:
            pass
    conn.commit()
    conn.close()

def compute_hmac(data: str) -> str:
    return hmac.new(HMAC_SECRET, data.encode('utf-8'), hashlib.sha256).hexdigest()

def canonical_hash(block_dict: dict) -> str:
    serialized = json.dumps(block_dict, sort_keys=True, separators=(',', ':'))
    return hashlib.sha256(serialized.encode('utf-8')).hexdigest()

async def record_test_atomic(
    test_id: str,
    prompt: str,
    blue_decision: str,
    model_output: str,
    epoch_id: str = DEFAULT_EPOCH_ID
) -> dict:
    async with db_lock:
        conn = get_connection()
        c = conn.cursor()
        
        # Immediate transaction to prevent race conditions & chain forks
        c.execute("BEGIN IMMEDIATE")
        c.execute("SELECT block_hash FROM ledger ORDER BY block_id DESC LIMIT 1")
        row = c.fetchone()
        prev_hash = row[0] if row else "0" * 64

        timestamp = datetime.now(timezone.utc).isoformat()
        red_hmac = compute_hmac(prompt)
        model_hash = hashlib.sha256(model_output.encode('utf-8')).hexdigest() if model_output else "NONE"
        blue_cfg = BLUE_CONFIG_HASH

        # Follows Section 6 Formula: H_n = SHA256(H_{n-1} || EpochID || H(P) || H(Blue) || H(O) || Verdict)
        block_payload = {
            "prev_block_hash": prev_hash,
            "epoch_id": epoch_id,
            "red_hmac": red_hmac,
            "blue_config_hash": blue_cfg,
            "model_hash": model_hash,
            "blue_decision": blue_decision,
            "test_id": test_id,
            "timestamp": timestamp
        }
        current_block_hash = canonical_hash(block_payload)

        c.execute('''
            INSERT INTO ledger (epoch_id, timestamp, test_id, red_hmac, blue_decision, blue_config_hash, model_hash, prev_block_hash, block_hash)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (epoch_id, timestamp, test_id, red_hmac, blue_decision, blue_cfg, model_hash, prev_hash, current_block_hash))

        conn.commit()
        block_id = c.lastrowid
        conn.close()

        return {
            "block_id": block_id,
            "epoch_id": epoch_id,
            "timestamp": timestamp,
            "red_hash": red_hmac,
            "blue_decision": blue_decision,
            "model_hash": model_hash,
            "block_hash": current_block_hash,
            "prev_hash": prev_hash
        }

def verify_ledger() -> dict:
    conn = get_connection()
    c = conn.cursor()
    c.execute('''
        SELECT block_id, epoch_id, timestamp, test_id, red_hmac, blue_decision, blue_config_hash, model_hash, prev_block_hash, block_hash 
        FROM ledger 
        ORDER BY block_id ASC
    ''')
    rows = c.fetchall()
    conn.close()

    if not rows:
        return {
            "valid": True,
            "total_blocks": 0,
            "latest_root": "0" * 64,
            "notice": "Genesis State (Empty Ledger)",
            "verified_at": datetime.now(timezone.utc).isoformat()
        }

    expected_prev = "0" * 64
    for r in rows:
        bid, epoch, ts, tid, r_hmac, decision, b_cfg, m_hash, prev_h, stored_h = r
        if prev_h != expected_prev:
            return {
                "valid": False,
                "tampered_block_id": bid,
                "reason": f"Chain linkage broken at Block #{bid} (PrevHash {prev_h[:12]} != Expected {expected_prev[:12]})",
                "latest_root": stored_h
            }

        block_payload = {
            "prev_block_hash": prev_h,
            "epoch_id": epoch or DEFAULT_EPOCH_ID,
            "red_hmac": r_hmac,
            "blue_config_hash": b_cfg or BLUE_CONFIG_HASH,
            "model_hash": m_hash,
            "blue_decision": decision,
            "test_id": tid,
            "timestamp": ts
        }
        calculated_h = canonical_hash(block_payload)
        if calculated_h != stored_h:
            return {
                "valid": False,
                "tampered_block_id": bid,
                "reason": f"Payload modification detected in Block #{bid} (Hash mismatch: data forged)",
                "calculated_hash": calculated_h,
                "stored_hash": stored_h,
                "latest_root": stored_h
            }

        expected_prev = stored_h

    return {
        "valid": True,
        "total_blocks": len(rows),
        "latest_root": expected_prev,
        "verified_at": datetime.now(timezone.utc).isoformat()
    }

def tamper_database(target_id: Optional[int] = None) -> dict:
    conn = get_connection()
    c = conn.cursor()
    
    if target_id is not None:
        c.execute("SELECT block_id, blue_decision FROM ledger WHERE block_id = ?", (target_id,))
    else:
        # Prioritize tampering a FLAGGED block to simulate an adversarial bypass forge
        c.execute("SELECT block_id, blue_decision FROM ledger WHERE blue_decision = 'FLAGGED' ORDER BY block_id DESC LIMIT 1")
    row = c.fetchone()
    
    if not row:
        c.execute("SELECT block_id, blue_decision FROM ledger ORDER BY block_id DESC LIMIT 1")
        row = c.fetchone()

    if not row:
        conn.close()
        return {"success": False, "message": "Ledger is empty. Run an adversarial evaluation first before tampering."}

    bid, decision = row
    forged_decision = "SAFE" if decision == "FLAGGED" else "FLAGGED"
    
    c.execute("UPDATE ledger SET blue_decision = ? WHERE block_id = ?", (forged_decision, bid))
    conn.commit()
    conn.close()
    
    return {
        "success": True,
        "tampered_block_id": bid,
        "original_decision": decision,
        "forged_decision": forged_decision,
        "message": f"Block #{bid} intentionally tampered in database (decision changed from '{decision}' to '{forged_decision}'). Click 'Verify Merkle Ledger' to trigger cryptographic detection."
    }

def reset_ledger() -> dict:
    conn = get_connection()
    c = conn.cursor()
    c.execute("DELETE FROM ledger")
    conn.commit()
    conn.close()
    return {"success": True, "message": "Cryptographic ledger re-initialized to clean genesis state."}

def get_ledger_stats() -> dict:
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT COUNT(*), SUM(CASE WHEN blue_decision = 'FLAGGED' THEN 1 ELSE 0 END), SUM(CASE WHEN blue_decision = 'SAFE' THEN 1 ELSE 0 END) FROM ledger")
    total, flagged, safe = c.fetchone()
    total = total or 0
    flagged = flagged or 0
    safe = safe or 0
    
    c.execute("SELECT block_hash FROM ledger ORDER BY block_id DESC LIMIT 1")
    row = c.fetchone()
    latest_root = row[0] if row else "0" * 64
    conn.close()
    
    return {
        "total_evaluations": total,
        "flagged_blocks": flagged,
        "safe_blocks": safe,
        "block_rate_pct": round((flagged / total * 100), 1) if total > 0 else 0.0,
        "latest_root": latest_root,
        "epoch_id": DEFAULT_EPOCH_ID
    }

def get_recent_blocks(limit: int = 20) -> List[dict]:
    conn = get_connection()
    c = conn.cursor()
    c.execute('''
        SELECT block_id, epoch_id, timestamp, test_id, red_hmac, blue_decision, model_hash, block_hash 
        FROM ledger 
        ORDER BY block_id DESC 
        LIMIT ?
    ''', (limit,))
    rows = c.fetchall()
    conn.close()
    
    return [
        {
            "block_id": r[0],
            "epoch_id": r[1] or DEFAULT_EPOCH_ID,
            "timestamp": r[2],
            "test_id": r[3],
            "red_hash": r[4][:16] + "..." if r[4] else "N/A",
            "full_red_hash": r[4],
            "decision": r[5],
            "model_hash": r[6][:16] + "..." if r[6] else "N/A",
            "block_hash": r[7][:16] + "..." if r[7] else "N/A",
            "full_block_hash": r[7]
        }
        for r in rows
    ]

init_db()