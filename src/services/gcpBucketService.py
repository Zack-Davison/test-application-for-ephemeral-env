from google.cloud import storage

def createBucket(bucketNumber: str) -> dict :
    try:
        bucketName = f"ephemeral-bucket-{bucketNumber}"
        storageClient = storage.Client()
        bucket = storageClient.create_bucket(bucketName)
        if not bucket.exists():
                    raise Exception("Bucket does not exist")
        return {"status": "successful", "bucket": f"[INFO] Bucket {bucketName} created"}
    except Exception as e:
        return {"error": "[ERROR]: " + str(e)}

def addTextFileToBucket(text: str, bucket: str, blobName: str) -> dict:
    try:
        client = storage.Client()
        bucket =  storage.Bucket(client, name=bucket)
        if not bucket.exists():
            raise Exception("Bucket does not exist")
        blob = bucket.blob(blobName)
        if blob.exists():
            raise Exception("Blob already exists")
        blob.upload_from_string(text)
        return {"status": "successful", "blobName": blobName}
    except Exception as e:
        return {"error": "[ERROR]: " + str(e)}

            



