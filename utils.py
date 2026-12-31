import os
import json
import boto3 #type: ignore
import psycopg2 #type: ignore
from models import Item

DB = os.getenv("INV_DB", "inventory")
HOST = os.getenv("INV_HOST")
PORT = os.getenv("INV_PORT", 5432)

def get_creds():
    secret_arn = os.environ["DB_SECRET_ARN"]
    client = boto3.client("secretsmanager", region_name="us-east-1")
    response = client.get_secret_value(
        SecretId=secret_arn
    )
    return json.loads(response["SecretString"])

def to_dict(data: tuple) -> dict:
    return {
        "id": data[0],
        "nombre": data[1],
        "cantidad": data[2]
    }

def parse_item(data: tuple):
    return Item.model_validate(data)

def parse_list(data: list[dict]):
    return [Item.model_validate(item) for item in data]

def get_session():
    credentials = get_creds()
    return psycopg2.connect(
        dbname=DB,
        user=credentials["username"],
        password=credentials["password"],
        host=HOST,
        port=PORT
    )

def get_items():
    session = get_session()
    with session.cursor() as cur:
        cur.execute("""SELECT * from inventory""")
        data = [to_dict(item) for item in cur.fetchall()]
    session.close()
    return parse_list(data)

def add_item(nombre: str, cantidad: int):
    session = get_session()
    with session.cursor() as cur:
        cur.execute("INSERT INTO inventory (nombre, cantidad) VALUES (%s, %s)", [nombre, cantidad])
    session.commit()
    session.close()