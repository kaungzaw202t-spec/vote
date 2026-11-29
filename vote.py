import asyncio
import hashlib
import uuid

def get_device_key():
    raw_id = str(uuid.getnode()).encode()
    return hashlib.sha256(raw_id).hexdigest()[:16].upper()

def check_approval():
    key = get_device_key()
    print(f"Your Device Key: {key}")

async def main():
    print("Vote tool စတင်အလုပ်လုပ်နေပါပြီ...")

if __name__ == "__main__":
    check_approval()
    asyncio.run(main())
