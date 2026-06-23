from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import text

from database import get_db
import models

from schemas import (
    ProductCreate,
    ProductUpdate,
    ProductResponse,
    StockUpdate,
    InventoryResponse
)

app = FastAPI()

# ---------------- CORS ----------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3002",
        "http://localhost:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------- HOME ----------------
@app.get("/")
def home():
    return {"message": "Warehouse AI Running"}


# ---------------- DB CHECK ----------------
@app.get("/db-check")
def db_check(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {"status": "Database Connected Successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ---------------- DASHBOARD KPI ----------------
@app.get("/dashboard")
def get_dashboard(db: Session = Depends(get_db)):

    total_products = db.query(models.Product).count()

    total_categories = len(
        set(
            p.category
            for p in db.query(models.Product).all()
        )
    )

    inventory = db.query(models.Inventory).all()

    total_inventory = sum(
        item.quantity
        for item in inventory
    )

    locations = db.query(models.Location).all()

    total_capacity = sum(
        l.capacity
        for l in locations
    )

    occupied = sum(
        l.occupied_capacity
        for l in locations
    )

    warehouse_utilization = round(
        (occupied / total_capacity) * 100,
        2
    ) if total_capacity else 0

    logs = db.query(models.PickingLog).all()

    avg_pick_time = round(
        sum(log.pick_time_seconds for log in logs)
        / len(logs),
        2
    ) if logs else 0

    avg_distance = round(
        sum(float(log.distance_meters) for log in logs)
        / len(logs),
        2
    ) if logs else 0

    pending_ai = db.query(
        models.AIRecommendation
    ).count()

    return {
        "total_products": total_products,
        "total_categories": total_categories,
        "total_inventory": total_inventory,
        "warehouse_utilization": warehouse_utilization,
        "avg_pick_time": avg_pick_time,
        "avg_distance": avg_distance,
        "pending_ai": pending_ai
    }


# ---------------- GET PRODUCTS ----------------
@app.get("/products", response_model=list[ProductResponse])
def get_products(db: Session = Depends(get_db)):
    return db.query(models.Product).all()


# ---------------- CREATE PRODUCT ----------------
@app.post("/products")
def create_product(product: ProductCreate, db: Session = Depends(get_db)):

    location = db.query(models.Location).filter(
        models.Location.occupied_capacity < models.Location.capacity
    ).order_by(models.Location.occupied_capacity.asc()).first()

    if not location:
        raise HTTPException(
            status_code=400,
            detail="No warehouse space available"
        )

    new_product = models.Product(
        sku_code=product.sku_code,
        product_name=product.product_name,
        category=product.category,
        weight=product.weight
    )

    db.add(new_product)
    db.flush()

    location.occupied_capacity = (
        location.occupied_capacity or 0
    ) + 1

    new_inventory = models.Inventory(
        product_id=new_product.product_id,
        location_id=location.location_id,
        quantity=1
    )

    db.add(new_inventory)

    db.commit()
    db.refresh(new_product)

    return {
        "message": "Product created successfully",
        "product_id": new_product.product_id
    }


# ---------------- UPDATE PRODUCT ----------------
@app.put("/products/{product_id}")
def update_product(
    product_id: int,
    product: ProductCreate,
    db: Session = Depends(get_db)
):

    db_product = db.query(models.Product).filter(
        models.Product.product_id == product_id
    ).first()

    if not db_product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    db_product.sku_code = product.sku_code
    db_product.product_name = product.product_name
    db_product.category = product.category
    db_product.weight = product.weight

    db.commit()

    return {
        "message": "Product updated successfully"
    }


# ---------------- DELETE PRODUCT ----------------
@app.delete("/products/{product_id}")
def delete_product(
    product_id: int,
    db: Session = Depends(get_db)
):

    product = db.query(models.Product).filter(
        models.Product.product_id == product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    inventory = db.query(models.Inventory).filter(
        models.Inventory.product_id == product_id
    ).first()

    if inventory:
        db.delete(inventory)

    db.delete(product)

    db.commit()

    return {
        "message": "Product deleted successfully"
    }


# ---------------- GET INVENTORY ----------------
@app.get("/inventory", response_model=list[InventoryResponse])
def get_inventory(db: Session = Depends(get_db)):
    return db.query(models.Inventory).all()


# ---------------- UPDATE STOCK ----------------
@app.put("/inventory/{product_id}")
def update_stock(
    product_id: int,
    data: StockUpdate,
    db: Session = Depends(get_db)
):

    inventory = db.query(models.Inventory).filter(
        models.Inventory.product_id == product_id
    ).first()

    if not inventory:
        raise HTTPException(
            status_code=404,
            detail="Inventory not found"
        )

    inventory.quantity = data.quantity

    db.commit()

    return {
        "message": "Stock updated successfully",
        "product_id": product_id,
        "new_quantity": inventory.quantity
    }


# ---------------- DEMAND FORECAST ----------------
@app.get("/forecast/{product_id}")
def get_forecast(
    product_id: int,
    db: Session = Depends(get_db)
):

    forecast = db.query(
        models.DemandForecast
    ).filter(
        models.DemandForecast.product_id == product_id
    ).all()

    if not forecast:
        raise HTTPException(
            status_code=404,
            detail="No forecast data found"
        )

    return forecast

# ---------------- AI OPTIMIZATION ----------------
@app.get("/ai/optimize")
def optimize_layout(db: Session = Depends(get_db)):

    recommendations = []

    forecasts = db.query(
        models.DemandForecast
    ).all()

    locations = db.query(
        models.Location
    ).all()

    if not locations:
        return {
            "message": "No locations available"
        }

    best_location = min(
        locations,
        key=lambda x: x.occupied_capacity
    )

    for forecast in forecasts:

        if forecast.predicted_demand > forecast.current_demand:

            recommendations.append({
                "product_id": forecast.product_id,
                "current_demand": forecast.current_demand,
                "predicted_demand": forecast.predicted_demand,
                "suggested_location": best_location.rack_no,
                "confidence": 95,
                "reason": "High predicted demand"
            })

    return recommendations
    
# ---------------- WAREHOUSE LOCATIONS ----------------
@app.get("/locations")
def get_locations(db: Session = Depends(get_db)):

    locations = db.query(models.Location).all()

    result = []

    for loc in locations:

        utilization = 0

        if loc.capacity and loc.capacity > 0:
            utilization = round(
                (loc.occupied_capacity / loc.capacity) * 100,
                2
            )

        result.append({
            "location_id": loc.location_id,
            "rack_no": loc.rack_no,
            "shelf_no": loc.shelf_no,
            "capacity": loc.capacity,
            "occupied_capacity": loc.occupied_capacity,
            "utilization": utilization
        })

    return result

# ---------------- WAREHOUSE HEATMAP ----------------
@app.get("/warehouse/heatmap")
def warehouse_heatmap(db: Session = Depends(get_db)):

    locations = db.query(models.Location).all()

    result = []

    for loc in locations:

        utilization = 0

        if loc.capacity > 0:
            utilization = round(
                (loc.occupied_capacity / loc.capacity) * 100,
                2
            )

        result.append({
            "rack": loc.rack_no,
            "shelf": loc.shelf_no,
            "utilization": utilization
        })

    return result

@app.get("/warehouse/layout")
def warehouse_layout(db: Session = Depends(get_db)):

    locations = db.query(models.Location).all()

    result = []

    for loc in locations:

        zone = db.query(models.Zone).filter(
            models.Zone.zone_id == loc.zone_id
        ).first()

        utilization = round(
            (loc.occupied_capacity / loc.capacity) * 100,
            2
        ) if loc.capacity else 0

        result.append({
            "zone": zone.zone_name if zone else "Unknown",
            "rack": loc.rack_no,
            "shelf": loc.shelf_no,
            "utilization": utilization
        })

    return result

@app.get("/ai/recommendations")
def ai_recommendations(db: Session = Depends(get_db)):

    recommendations = []

    low_stock = db.query(models.Inventory).filter(
        models.Inventory.quantity < 5
    ).all()

    for item in low_stock:
        recommendations.append({
            "product_id": item.product_id,
            "reason": "Low stock - reorder needed",
            "suggestion": "Restock immediately"
        })

    return recommendations