import hashlib

from cryptography.hazmat.primitives.asymmetric import (
    rsa,
    dsa,
    padding
)

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend
import time


# =========================================================
# RSA KEY GENERATION
# =========================================================

def generate_rsa_keys():

    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048,
        backend=default_backend()
    )

    public_key = private_key.public_key()

    return private_key, public_key


# =========================================================
# DSA KEY GENERATION
# =========================================================

def generate_dsa_keys():

    private_key = dsa.generate_private_key(
        key_size=2048,
        backend=default_backend()
    )

    public_key = private_key.public_key()

    return private_key, public_key


# =========================================================
# HASHING
# =========================================================

def generate_hash(message):

    sha256 = hashlib.sha256()
    sha256.update(message.encode())

    return sha256.hexdigest()


# =========================================================
# RSA SIGNATURE
# =========================================================

def rsa_sign(private_key, message):

    signature = private_key.sign(
        message.encode(),
        padding.PSS(
            mgf=padding.MGF1(
                hashes.SHA256()
            ),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )

    return signature


def rsa_verify(public_key, message, signature):

    try:

        public_key.verify(
            signature,
            message.encode(),
            padding.PSS(
                mgf=padding.MGF1(
                    hashes.SHA256()
                ),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )

        return True

    except Exception:

        return False


# =========================================================
# DSA SIGNATURE
# =========================================================

def dsa_sign(private_key, message):

    signature = private_key.sign(
        message.encode(),
        hashes.SHA256()
    )

    return signature


def dsa_verify(public_key, message, signature):

    try:

        public_key.verify(
            signature,
            message.encode(),
            hashes.SHA256()
        )

        return True

    except Exception:

        return False


# =========================================================
# RSA ENCRYPTION
# =========================================================

def rsa_encrypt(public_key, message):

    ciphertext = public_key.encrypt(
        message.encode(),
        padding.OAEP(
            mgf=padding.MGF1(
                algorithm=hashes.SHA256()
            ),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    return ciphertext


def rsa_decrypt(private_key, ciphertext):

    plaintext = private_key.decrypt(
        ciphertext,
        padding.OAEP(
            mgf=padding.MGF1(
                algorithm=hashes.SHA256()
            ),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    return plaintext.decode()


def benchmark_algorithms(
        rsa_private,
        rsa_public,
        dsa_private,
        dsa_public):

    print("\n========== PERFORMANCE BENCHMARK ==========")

    test_message = (
        "This is a benchmark test message "
        * 10
    )

    print("\nMessage Length:",
          len(test_message),
          "characters")

    # =====================================
    # RSA SIGN
    # =====================================

    start = time.perf_counter()

    rsa_signature = rsa_sign(
        rsa_private,
        test_message
    )

    rsa_sign_time = (
        time.perf_counter() - start
    )

    # =====================================
    # RSA VERIFY
    # =====================================

    start = time.perf_counter()

    rsa_verify(
        rsa_public,
        test_message,
        rsa_signature
    )

    rsa_verify_time = (
        time.perf_counter() - start
    )

    # =====================================
    # DSA SIGN
    # =====================================

    start = time.perf_counter()

    dsa_signature = dsa_sign(
        dsa_private,
        test_message
    )

    dsa_sign_time = (
        time.perf_counter() - start
    )

    # =====================================
    # DSA VERIFY
    # =====================================

    start = time.perf_counter()

    dsa_verify(
        dsa_public,
        test_message,
        dsa_signature
    )

    dsa_verify_time = (
        time.perf_counter() - start
    )

    # =====================================
    # RSA ENCRYPT
    # =====================================

    short_message = (
        "Confidential Message"
    )

    start = time.perf_counter()

    ciphertext = rsa_encrypt(
        rsa_public,
        short_message
    )

    rsa_encrypt_time = (
        time.perf_counter() - start
    )

    # =====================================
    # RSA DECRYPT
    # =====================================

    start = time.perf_counter()

    rsa_decrypt(
        rsa_private,
        ciphertext
    )

    rsa_decrypt_time = (
        time.perf_counter() - start
    )

    # =====================================
    # RESULTS
    # =====================================

    print("\nRESULTS")
    print("-" * 50)

    print(
        f"RSA Signing Time      : "
        f"{rsa_sign_time:.6f} sec"
    )

    print(
        f"RSA Verification Time : "
        f"{rsa_verify_time:.6f} sec"
    )

    print(
        f"DSA Signing Time      : "
        f"{dsa_sign_time:.6f} sec"
    )

    print(
        f"DSA Verification Time : "
        f"{dsa_verify_time:.6f} sec"
    )

    print(
        f"RSA Encryption Time   : "
        f"{rsa_encrypt_time:.6f} sec"
    )

    print(
        f"RSA Decryption Time   : "
        f"{rsa_decrypt_time:.6f} sec"
    )

    print("\nANALYSIS")
    print("-" * 50)

    if rsa_sign_time < dsa_sign_time:
        print(
            "RSA signing was faster."
        )
    else:
        print(
            "DSA signing was faster."
        )

    if rsa_verify_time < dsa_verify_time:
        print(
            "RSA verification was faster."
        )
    else:
        print(
            "DSA verification was faster."
        )

    print(
        "\nRSA supports encryption "
        "and decryption."
    )

    print(
        "DSA supports digital "
        "signatures only."
    )

# =========================================================
# MENU
# =========================================================

def display_menu():

    print("\n======================================")
    print(" DIGITAL SIGNATURE SYSTEM ")
    print("======================================")
    print("1. Sign with RSA")
    print("2. Verify RSA")
    print("3. Sign with DSA")
    print("4. Verify DSA")
    print("5. Tamper Message")
    print("6. Compare Algorithms")
    print("7. RSA Encryption Demo")
    print("8. Performance Benchmark")
    print("9. Exit")


# =========================================================
# MAIN PROGRAM
# =========================================================

def main():

    rsa_private, rsa_public = generate_rsa_keys()
    dsa_private, dsa_public = generate_dsa_keys()

    rsa_message = None
    rsa_signature = None

    dsa_message = None
    dsa_signature = None

    while True:

        display_menu()

        choice = input("\nSelect option: ")

        # =================================================
        # SIGN WITH RSA
        # =================================================

        if choice == "1":

            print("\n========== RSA SIGNING ==========")

            message = input("Enter message: ")

            hash_value = generate_hash(message)

            print("\nOriginal Message:")
            print(message)

            print("\nSHA-256 Hash:")
            print(hash_value)

            signature = rsa_sign(
                rsa_private,
                message
            )

            print("\nRSA Signature:")
            print(signature.hex())

            rsa_message = message
            rsa_signature = signature

            print("\nRSA message signed successfully.")

        # =================================================
        # VERIFY RSA
        # =================================================

        elif choice == "2":

            print("\n========== RSA VERIFICATION ==========")

            if rsa_message is None:

                print("No RSA signed message found.")
                continue

            print("\nMessage:")
            print(rsa_message)

            print("\nSignature:")
            print(rsa_signature.hex())

            verification = rsa_verify(
                rsa_public,
                rsa_message,
                rsa_signature
            )

            if verification:

                print("\nSUCCESS")
                print("RSA Signature VALID")
                print("Integrity preserved.")
                print("Sender authenticated.")

            else:

                print("\nFAILED")
                print("RSA Signature INVALID")
                print("Message was modified.")

        # =================================================
        # SIGN WITH DSA
        # =================================================

        elif choice == "3":

            print("\n========== DSA SIGNING ==========")

            message = input("Enter message: ")

            hash_value = generate_hash(message)

            print("\nOriginal Message:")
            print(message)

            print("\nSHA-256 Hash:")
            print(hash_value)

            signature = dsa_sign(
                dsa_private,
                message
            )

            print("\nDSA Signature:")
            print(signature.hex())

            dsa_message = message
            dsa_signature = signature

            print("\nDSA message signed successfully.")

        # =================================================
        # VERIFY DSA
        # =================================================

        elif choice == "4":

            print("\n========== DSA VERIFICATION ==========")

            if dsa_message is None:

                print("No DSA signed message found.")
                continue

            print("\nMessage:")
            print(dsa_message)

            print("\nSignature:")
            print(dsa_signature.hex())

            verification = dsa_verify(
                dsa_public,
                dsa_message,
                dsa_signature
            )

            if verification:

                print("\nSUCCESS")
                print("DSA Signature VALID")
                print("Integrity preserved.")
                print("Sender authenticated.")

            else:

                print("\nFAILED")
                print("DSA Signature INVALID")
                print("Message was modified.")

        # =================================================
        # TAMPER MESSAGE
        # =================================================

        elif choice == "5":

            print("\n========== TAMPER MESSAGE ==========")

            print("1. Tamper RSA Message")
            print("2. Tamper DSA Message")

            tamper_choice = input("Choice: ")

            if tamper_choice == "1":

                if rsa_message is None:

                    print("No RSA message available.")
                    continue

                print("\nCurrent RSA Message:")
                print(rsa_message)

                rsa_message = input(
                    "\nEnter tampered message: "
                )

                print("RSA message tampered.")

            elif tamper_choice == "2":

                if dsa_message is None:

                    print("No DSA message available.")
                    continue

                print("\nCurrent DSA Message:")
                print(dsa_message)

                dsa_message = input(
                    "\nEnter tampered message: "
                )

                print("DSA message tampered.")

        # =================================================
        # COMPARE RSA VS DSA
        # =================================================

        elif choice == "6":

            print("\n========== RSA vs DSA ==========")

            print("\nFEATURE COMPARISON")
            print("--------------------------------")
            print("RSA : Encryption + Signatures")
            print("DSA : Signatures Only")
            print("RSA : Faster verification")
            print("DSA : Faster signing")
            print("RSA : Based on Integer Factorization")
            print("DSA : Based on Discrete Logarithms")

            print("\nDEMONSTRATION")
            print("--------------------------------")

            sample_message = "Confidential Data"

            print("\nOriginal Message:")
            print(sample_message)

            ciphertext = rsa_encrypt(
                rsa_public,
                sample_message
            )

            print("\nRSA Ciphertext:")
            print(ciphertext.hex())

            decrypted = rsa_decrypt(
                rsa_private,
                ciphertext
            )

            print("\nRSA Decrypted Message:")
            print(decrypted)

            print("\nRSA Result:")
            print("Encryption and decryption successful.")

            print("\nAttempting DSA Encryption...")

            try:

                dsa_public.encrypt(
                    b"Confidential Data"
                )

            except AttributeError:

                print(
                    "ERROR: DSA does not support encryption."
                )

            print("\nConclusion:")
            print(
                "RSA provides confidentiality through encryption."
            )
            print(
                "DSA provides authentication and integrity only."
            )

        # =================================================
        # RSA ENCRYPTION DEMO
        # =================================================

        elif choice == "7":

            print("\n========== RSA ENCRYPTION DEMO ==========")

            message = input(
                "Enter secret message: "
            )

            ciphertext = rsa_encrypt(
                rsa_public,
                message
            )

            print("\nOriginal Message:")
            print(message)

            print("\nEncrypted Ciphertext:")
            print(ciphertext.hex())

            decrypted = rsa_decrypt(
                rsa_private,
                ciphertext
            )

            print("\nDecrypted Message:")
            print(decrypted)

            print(
                "\nRSA successfully encrypted and decrypted the message."
            )

        elif choice == "8":

            benchmark_algorithms(
                rsa_private,
                rsa_public,
                dsa_private,
                dsa_public
            )

        # =================================================
        # EXIT
        # =================================================

        elif choice == "9":

            print("\nExiting program...")
            break

        else:

            print("\nInvalid option.")


# =========================================================
# RUN PROGRAM
# =========================================================

if __name__ == "__main__":
    main()