import os
from google.cloud import storage

def main():
    input_bucket = os.environ["INPUT_BUCKET"]
    input_file = os.environ["INPUT_FILE"]
    output_bucket = os.environ["PROCESSED_BUCKET"]

    client = storage.Client()
    
    # 1. Download large file to local disk (/tmp is backed by memory in Cloud Run)
    local_path = f"/tmp/{os.path.basename(input_file)}"
    client.bucket(input_bucket).blob(input_file).download_to_filename(local_path)

    # 2. Perform heavy ETL transformation
    print(f"Transforming {local_path}...")
    processed_path = f"{local_path}.processed"
    # ... your transformation logic ...

    # 3. Upload result and exit cleanly
    client.bucket(output_bucket).blob(f"processed/{os.path.basename(input_file)}").upload_from_filename(processed_path)
    print("ETL complete.")

if __name__ == "__main__":
    main()
