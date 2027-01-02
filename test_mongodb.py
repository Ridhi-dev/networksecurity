from pymongo import MongoClient
uri = "mongodb+srv://daringpriya53_db_user:kxeKipUEpzoi3iwQ@cluster0.uy14v2l.mongodb.net/"
client = MongoClient(uri)
try:
    client.admin.command("ping")
    print("Connected successfully")
    client.close()

except Exception as e:
    raise Exception(
        "The following error occurred: ", e)