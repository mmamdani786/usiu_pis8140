"""
=========================================================
BLOCKCHAIN FUNDAMENTALS DEMONSTRATION
=========================================================
"""
import hashlib
import json
from datetime import datetime

class Block:
    def __init__(self,index,timestamp,data,previous_hash):
        self.index=index
        self.timestamp=timestamp
        self.data=data
        self.previous_hash=previous_hash
        self.hash=self.calculate_hash()

    def calculate_hash(self):
        block_contents=json.dumps({
            "index":self.index,
            "timestamp":self.timestamp,
            "data":self.data,
            "previous_hash":self.previous_hash
        },sort_keys=True)
        return hashlib.sha256(block_contents.encode()).hexdigest()

    def display(self):
        print("-"*80)
        print(f"Block Number : {self.index}")
        print(f"Timestamp    : {self.timestamp}")
        print(f"Data         : {self.data}")
        print(f"Previous Hash: {self.previous_hash}")
        print(f"Current Hash : {self.hash}")
        print("-"*80)

class Blockchain:
    def __init__(self):
        self.chain=[self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0,str(datetime.now()),"Genesis Block","0")

    def latest_block(self):
        return self.chain[-1]

    def add_block(self,data):
        prev=self.latest_block()
        self.chain.append(Block(len(self.chain),str(datetime.now()),data,prev.hash))

    def display_chain(self):
        for b in self.chain:
            b.display()

    def verify_chain(self):
        valid=True
        for i in range(1,len(self.chain)):
            cur=self.chain[i]
            prev=self.chain[i-1]
            if cur.hash!=cur.calculate_hash():
                print(f"Block {cur.index} has been modified.")
                valid=False
            if cur.previous_hash!=prev.hash:
                print(f"Broken link at block {cur.index}.")
                valid=False
        print("Blockchain is VALID." if valid else "Blockchain integrity FAILED.")

    def tamper_block(self,n,new_data):
        if n<=0 or n>=len(self.chain):
            print("Invalid block number.")
            return
        self.chain[n].data=new_data
        print(f"Block {n} tampered.")

    def rebuild_chain(self):
        for i,b in enumerate(self.chain):
            b.previous_hash="0" if i==0 else self.chain[i-1].hash
            b.hash=b.calculate_hash()
        print("Blockchain rebuilt.")

def main():
    bc=Blockchain()
    while True:
        print("\n1.Add Block\n2.Display Blockchain\n3.Verify Blockchain\n4.Tamper Block\n5.Rebuild Blockchain\n6.Exit")
        c=input("Choice: ")
        if c=="1":
            bc.add_block(input("Transaction data: "))
        elif c=="2":
            bc.display_chain()
        elif c=="3":
            bc.verify_chain()
        elif c=="4":
            bc.tamper_block(int(input("Block number: ")),input("New data: "))
        elif c=="5":
            bc.rebuild_chain()
        elif c=="6":
            break
        else:
            print("Invalid choice.")

if __name__=="__main__":
    main()
