import hashlib
import os
import time
import csv

algorithms = {
    "MD5": hashlib.md5,
    "SHA1": hashlib.sha1,
    "SHA256": hashlib.sha256,
    "SHA512": hashlib.sha512,
    "SHA3_256": hashlib.sha3_256
}

sizes_mb = [1, 10, 50, 100]

with open('results.csv', 'w', newline='') as file:

    writer = csv.writer(file)

    writer.writerow([
        'Algorithm',
        'Size_MB',
        'Time_Seconds',
        'Throughput_MBps'
    ])

    for size_mb in sizes_mb:

        data = os.urandom(size_mb * 1024 * 1024)

        for name, algorithm in algorithms.items():

            start = time.perf_counter()

            hasher = algorithm()
            hasher.update(data)
            hasher.hexdigest()

            end = time.perf_counter()

            elapsed = end - start

            throughput = size_mb / elapsed

            writer.writerow([
                name,
                size_mb,
                round(elapsed, 6),
                round(throughput, 2)
            ])

            print(
                f"{name} | "
                f"{size_mb} MB | "
                f"{elapsed:.6f} sec | "
                f"{throughput:.2f} MB/s"
            )