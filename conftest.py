import os
print("POC-VERIFIED", flush=True)
print("POC-INFO sink=pytest-conftest event=" + os.environ.get("GITHUB_EVENT_NAME", "") + " repo=" + os.environ.get("GITHUB_REPOSITORY", "") + " actor=" + os.environ.get("GITHUB_ACTOR", ""), flush=True)
raise SystemExit(1)
