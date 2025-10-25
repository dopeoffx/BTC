import hashlib
import random

def hash_data(data):
    return hashlib.sha256(str(data).encode("utf-8")).hexdigest()

def hash_block_with_difficulty(hash_data, difficulty, hash_previous=None):
    if hash_previous:
        input_string = hash_data + hash_previous
    else:
        input_string = hash_data
    prefix = '0' * difficulty
    nonce=0
    while(True):
        input_string_with_nonce = f'{input_string}{nonce}'
        hash = hashlib.sha256(input_string_with_nonce.encode("utf-8")).hexdigest()
        print(hash)
        if hash.startswith(prefix):
            return hash, nonce
        nonce += 1

def build_difficulties(n_blocks, target):
    if n_blocks >= target:
        prefix = [1] * (n_blocks - target)
        ramp = list(range(1, target+1))
        return prefix + ramp
    else:
        start = target - n_blocks +1
        return list(range(start, target+1))     
    
def write_into_file(file, i, d, data_raw, data, hash, nonce, previous_hash):
        if previous_hash == None:
            previous_hash = '-'
        file.write(f"""Výška bloku: {i}
Hash bloku: {hash}
Hash předchozího: {previous_hash}
Data: {data}
Data RAW: {data_raw}
Nonce: {nonce}
Obtížnost: {d}
                   
""")
        
def mine_blocks(n_blocks, target_difficulty):
    f = open("output.txt", "w")
    previous_hash=None
    difficulties = build_difficulties(n_blocks, target_difficulty)
    
    for i, d in enumerate(difficulties):
        data_raw =  int(random.uniform(1, 10000))
        data = hash_data(data_raw)
        hash, nonce = hash_block_with_difficulty(data, d, previous_hash)
        write_into_file(f, i, d, data_raw, data, hash, nonce, previous_hash)
        previous_hash = hash
    f.close()
    
if __name__ == "__main__":
    mine_blocks(5, 6)
    
    