from fastapi import FastAPI
from services.gcpBucketService import createBucket, addTextFileToBucket
app = FastAPI()

@app.get("/bucket/{bucketNumber}")
def addBucket(bucketNumber: str):
    response = createBucket(bucketNumber)
    return response

@app.post("/bucket/createItem/{bucketName}/{blobName}/{blobText}")
def createTextBlob(bucketName: str, blobName: str, blobText: str):
    response = addTextFileToBucket(blobText, bucketName, blobName)
    return response