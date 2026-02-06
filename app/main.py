from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas, crud, database, utils
import logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Address Book API")

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/addresses/", response_model=schemas.Address)
def create_address(address: schemas.AddressCreate, db: Session = Depends(get_db)):
    logger.info(f"Creating address: {address.name}")
    return crud.create_address(db, address)


@app.get("/addresses/", response_model=list[schemas.Address])
def read_addresses(db: Session = Depends(get_db)):
    """
    Retrieve all saved addresses from the database.
    """
    return crud.get_addresses(db)

@app.put("/addresses/{address_id}", response_model=schemas.Address)
def update_address(address_id: int, address: schemas.AddressUpdate, db: Session = Depends(get_db)):
    db_address = crud.update_address(db, address_id, address)
    if not db_address:
        raise HTTPException(status_code=404, detail="Address not found")
    return db_address

@app.delete("/addresses/{address_id}")
def delete_address(address_id: int, db: Session = Depends(get_db)):
    db_address = crud.delete_address(db, address_id)
    if not db_address:
        raise HTTPException(status_code=404, detail="Address not found")
    return {"detail": "Address deleted successfully"}


@app.get("/addresses/nearby/", response_model=list[schemas.Address])
def get_nearby(lat: float, lon: float, distance_km: float, db: Session = Depends(get_db)):
    addresses = crud.get_addresses(db)
    nearby = [
        addr for addr in addresses
        if utils.haversine(lat, lon, addr.latitude, addr.longitude) <= distance_km
    ]
    return nearby