"""
Simple Blockchain Module for KYC
- Creates Ethereum wallets
- Stores KYC hashes on local blockchain
- Verifies KYC records
"""

import json
import hashlib
from datetime import datetime
from pathlib import Path
from eth_account import Account
from eth_keys import keys

class SimpleBlockchain:
    def __init__(self):
        self.blockchain_file = Path("blockchain_records.json")
        self.wallets_file = Path("kyc_wallets.json")
        self.load_or_create_blockchain()
        
    def load_or_create_blockchain(self):
        """Load blockchain from file or create new"""
        if self.blockchain_file.exists():
            with open(self.blockchain_file, 'r') as f:
                self.records = json.load(f)
        else:
            self.records = []
            
    def save_blockchain(self):
        """Save blockchain to file"""
        with open(self.blockchain_file, 'w') as f:
            json.dump(self.records, f, indent=2)
    
    def create_wallet(self, email):
        """Create a new Ethereum wallet for user"""
        try:
            # Generate new account
            account = Account.create()
            wallet_data = {
                "email": email,
                "address": account.address,
                "private_key": account.key.hex(),
                "created_at": datetime.now().isoformat(),
                "kyc_hash": None,
                "kyc_verified": False
            }
            
            # Save to file
            wallets = []
            if self.wallets_file.exists():
                with open(self.wallets_file, 'r') as f:
                    wallets = json.load(f)
            
            wallets.append(wallet_data)
            with open(self.wallets_file, 'w') as f:
                json.dump(wallets, f, indent=2)
            
            return {
                "success": True,
                "email": email,
                "address": account.address,
                "message": f"Wallet created for {email}"
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def get_wallet(self, email):
        """Get wallet for user"""
        if self.wallets_file.exists():
            with open(self.wallets_file, 'r') as f:
                wallets = json.load(f)
                for wallet in wallets:
                    if wallet["email"] == email:
                        return wallet
        return None
    
    def store_kyc_hash(self, email, aadhaar, pan, dob):
        """Store KYC data hash on blockchain"""
        try:
            # Create hash of KYC data
            kyc_string = f"{email}|{aadhaar}|{pan}|{dob}|{datetime.now().isoformat()}"
            kyc_hash = hashlib.sha256(kyc_string.encode()).hexdigest()
            
            # Create blockchain record
            record = {
                "tx_hash": f"0x{hashlib.sha256(kyc_string.encode()).hexdigest()}",
                "block": len(self.records) + 1,
                "email": email,
                "kyc_hash": kyc_hash,
                "aadhaar_hash": hashlib.sha256(aadhaar.encode()).hexdigest(),
                "pan_hash": hashlib.sha256(pan.encode()).hexdigest(),
                "timestamp": datetime.now().isoformat(),
                "status": "VERIFIED",
                "chain": "ethereum-local"
            }
            
            self.records.append(record)
            self.save_blockchain()
            
            # Update wallet
            if self.wallets_file.exists():
                with open(self.wallets_file, 'r') as f:
                    wallets = json.load(f)
                
                for wallet in wallets:
                    if wallet["email"] == email:
                        wallet["kyc_hash"] = kyc_hash
                        wallet["kyc_verified"] = True
                        wallet["verified_at"] = datetime.now().isoformat()
                
                with open(self.wallets_file, 'w') as f:
                    json.dump(wallets, f, indent=2)
            
            return {
                "success": True,
                "tx_hash": record["tx_hash"],
                "block": record["block"],
                "kyc_hash": kyc_hash,
                "message": f"KYC stored on blockchain at block {record['block']}"
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def verify_kyc(self, email, kyc_hash):
        """Verify if KYC record exists on blockchain"""
        try:
            for record in self.records:
                if record["email"] == email and record["kyc_hash"] == kyc_hash:
                    return {
                        "verified": True,
                        "block": record["block"],
                        "tx_hash": record["tx_hash"],
                        "timestamp": record["timestamp"],
                        "message": f"KYC verified at block {record['block']}"
                    }
            
            return {
                "verified": False,
                "message": "KYC record not found on blockchain"
            }
        except Exception as e:
            return {"verified": False, "error": str(e)}
    
    def get_all_records(self):
        """Get all blockchain records"""
        return {
            "total_records": len(self.records),
            "records": self.records
        }
    
    def get_user_records(self, email):
        """Get all blockchain records for a user"""
        user_records = [r for r in self.records if r["email"] == email]
        return {
            "email": email,
            "total_records": len(user_records),
            "records": user_records
        }


# Global blockchain instance
blockchain = SimpleBlockchain()
