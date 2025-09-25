import hashlib
import time

class Block:
    def __init__(self, index, data, previous_hash):
        self.index = index
        self.timestamp = time.time()
        self.data = data
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        content = str(self.index) + str(self.timestamp) + str(self.data) + str(self.previous_hash)
        return hashlib.sha256(content.encode()).hexdigest()

class CentralBlockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0, "Genesis Block", "0")

    def get_last_block(self):
        return self.chain[-1]

    def add_block(self, data):
        last_block = self.get_last_block()
        new_block = Block(last_block.index + 1, data, last_block.hash)
        self.chain.append(new_block)

    def get_block(self, index):
        if 0 <= index < len(self.chain):
            return self.chain[index]
        else:
            return None

    def explore_chain(self):
        for block in self.chain:
            print("Index:", block.index)
            print("Timestamp:", time.ctime(block.timestamp))
            print("Data:", block.data)
            print("Previous Hash:", block.previous_hash)
            print("Hash:", block.hash)
            print("="*40)

bc = CentralBlockchain()
bc.add_block("First Data")
bc.add_block("Second Data")
bc.add_block("Third Data")
bc.explore_chain()
blk = bc.get_block(1)
if blk:
    print("Block 1 Data:", blk.data)
