import boto3
from botocore.exceptions import NoCredentialsError, ClientError

bucket_name = input("Enter bucket name: ")
file_path = input("Enter file path: ")

s3 = boto3.client("s3")

try:
    s3.upload_file(file_path, bucket_name, file_path)

    print("File uploaded successfully.")

    print("\nFiles inside bucket:")

    response = s3.list_objects_v2(Bucket=bucket_name)

    if "Contents" in response:
        for obj in response["Contents"]:
            print(obj["Key"])
    else:
        print("Bucket is empty.")

except FileNotFoundError:
    print("File not found.")

except NoCredentialsError:
    print("AWS credentials not found.")

except ClientError as e:
    print(e)