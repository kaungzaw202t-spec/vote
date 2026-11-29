import asyncio
import hashlib
import sys
import uuid
import requests

KEYS_URL = "https://raw.githubusercontent.com/kaungzaw202t-spec/vote/main/keys.txt"


def get_device_key() -> str:
    raw_id = str(uuid.getnode()).encode()
    return hashlib.sha256(raw_id).hexdigest()[:16].upper()


def fetch_approved_keys() -> set[str]:
    response = requests.get(KEYS_URL, timeout=10)
    response.raise_for_status()
    return {
        line.strip().upper()
        for line in response.text.splitlines()
        if line.strip() and not line.strip().startswith("#")
    }


def check_approval() -> bool:
    key = get_device_key()
    print(f"Your Device Key: {key}")
    print("ခွင့်ပြုချက် စစ်ဆေးနေပါသည်...")

    try:
        approved_keys = fetch_approved_keys()
    except requests.RequestException as exc:
        print(f"Key စာရင်းကို ချိတ်ဆက်မရပါ: {exc}")
        sys.exit(1)

    if key in approved_keys:
        print("ခွင့်ပြုချက် အောင်မြင်ပါသည်။")
        return True

    print("ခွင့်ပြုချက် မရှိသေးပါ။ Admin ဆီ ဒီ Key ကို ပို့ပေးပါ။")
    sys.exit(1)


async def main():
    print("Vote tool စတင်အလုပ်လုပ်နေပါပြီ...")


if __name__ == "__main__":
    check_approval()
    asyncio.run(main())
