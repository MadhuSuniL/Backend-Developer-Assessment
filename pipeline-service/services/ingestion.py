import requests
from sqlalchemy.dialects.postgresql import insert
from models.customer import Customer

FLASK_URL = "http://mock-server:5000/api/customers"

def ingest_data(db):
    page = 1
    limit = 10
    total_processed = 0

    while True:
        resp = requests.get(FLASK_URL, params={"page": page, "limit": limit})
        payload = resp.json()
        data = payload["data"]

        if not data:
            break

        for row in data:
            stmt = insert(Customer).values(**row)
            stmt = stmt.on_conflict_do_update(
                index_elements=["customer_id"],
                set_=row
            )
            db.execute(stmt)
            total_processed += 1

        db.commit()
        page += 1

    return total_processed
