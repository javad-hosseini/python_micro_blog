from flask import Flask, render_template, request
from pymongo import MongoClient
import datetime
from dotenv import load_dotenv
import os

load_dotenv(verbose=True)

def create_app():
    app = Flask(__name__)

    # اینا از فایل .env میخوان، اگه نبود از پیش‌فرض استفاده میکنن
    mongo_uri = os.getenv('MONGO_URI')
    db_name = os.getenv('MONGO_DB_NAME')
    collection_name = os.getenv('MONGO_COLLECTION')

    client = MongoClient(mongo_uri)
    db = client[db_name]
    entries_collection = db[collection_name]

    @app.route('/', methods=['GET', 'POST'])
    def home():

        if request.method == 'POST':

            entry_content = request.form.get('content')

            formatted_date = datetime.datetime.today().strftime('%Y-%m-%d')

            entries_collection.insert_one({
                "content": entry_content,
                "date": formatted_date
            })

        entries = entries_collection.find()

        entries_with_date = [
            (
                entry["content"],
                entry["date"],
                datetime.datetime.strptime(
                    entry["date"],
                    "%Y-%m-%d"
                ).strftime("%b %d, %Y")
            )
            for entry in entries
        ]

        return render_template(
            'home.html',
            entries=entries_with_date
        )
    return app
