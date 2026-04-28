import time
import numpy as np
from PIL import Image
import os

orig_arr = np.array(Image.open(r"C:\Users\Gharib\Desktop\Third year\Second Term\Multi Media\Project\Devops image.png").convert("L"))

def rle_encode(arr):
    flat = arr.flatten()
    encoded = []
    i = 0
    while i < len(flat):
        count = 1
        while i + count < len(flat) and flat[i + count] == flat[i] and count < 255:
            count += 1
        encoded.append((count, flat[i]))
        i += count
    return encoded

def rle_decode(encoded, shape):
    flat = []
    for c, v in encoded: flat.extend([v] * c)
    return np.array(flat, dtype=np.uint8).reshape(shape)

start = time.time()
encoded = rle_encode(orig_arr)
compress_time = time.time() - start

start = time.time()
decoded_arr = rle_decode(encoded, orig_arr.shape)
decompress_time = time.time() - start

Image.fromarray(decoded_arr, mode="L").save("decompressed.png")




original_size = os.path.getsize(r"C:\Users\Gharib\Desktop\Third year\Second Term\Multi Media\Project\Devops image.png") / 1024
compressed_size = (len(encoded) * 2) / 1024 
compression_ratio = original_size / compressed_size

print(f"original size: {original_size:.2f} ")
print(f"compressed file size: {compressed_size:.2f} ")
print(f"compression ratio: {compression_ratio:.2f} : ")
print(f"execution time (compress): {compress_time * 1000:.2f} ")
print(f"execution time (decompress): {decompress_time * 1000:.2f} ")