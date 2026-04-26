
from huggingface_hub import login, create_repo, upload_file
import os

login()

create_repo(
    repo_id="RachnaKumari/sales-forecast-space",
    repo_type="space",
    space_sdk="docker",
    exist_ok=True
)

files_to_upload = [
    "app.py",
    "requirements.txt",
    "Dockerfile"
]

for file in files_to_upload:
    upload_file(
        path_or_fileobj=file,
        path_in_repo=file,
        repo_id="RachnaKumari/sales-forecast-space",
        repo_type="space"
    )

print("Deployment Successful!")
