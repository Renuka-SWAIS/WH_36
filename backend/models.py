from sqlalchemy import Column, Integer, String, Numeric, ForeignKey, TIMESTAMP, Date
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from .database import Base   # ✅ FIXED

# ---------------- USERS ----------------
class User(Base):
    __tablename__ = "wh_users"

    user_id = Column(Integer, primary_key=True, autoincrement=True)
    full_name = Column(String(100))
    email = Column(String(100), unique=True)
    password = Column(String(255))
    role = Column(String(50))
    created_at = Column(TIMESTAMP, server_default=func.now())


# ---------------- PRODUCTS ----------------
class Product(Base):
    __tablename__ = "wh_products"

    product_id = Column(Integer, primary_key=True, autoincrement=True)
    sku_code = Column(String(50), nullable=False, unique=True)
    product_name = Column(String(100), nullable=False)
    category = Column(String(50), nullable=False)

    weight = Column(Numeric(10, 2))
    length_cm = Column(Numeric(10, 2))
    width_cm = Column(Numeric(10, 2))
    height_cm = Column(Numeric(10, 2))

    inventory = relationship("Inventory", back_populates="product")


# ---------------- ZONES ----------------
class Zone(Base):
    __tablename__ = "wh_zones"

    zone_id = Column(Integer, primary_key=True, autoincrement=True)
    zone_name = Column(String(50))
    description = Column(String(255))

    locations = relationship("Location", back_populates="zone")


# ---------------- LOCATIONS ----------------
class Location(Base):
    __tablename__ = "wh_locations"

    location_id = Column(Integer, primary_key=True, autoincrement=True)
    zone_id = Column(Integer, ForeignKey("wh_zones.zone_id"))

    rack_no = Column(String(20))
    shelf_no = Column(String(20))

    capacity = Column(Integer, default=100)
    occupied_capacity = Column(Integer, default=0)

    zone = relationship("Zone", back_populates="locations")
    inventory = relationship("Inventory", back_populates="location")


# ---------------- INVENTORY ----------------
class Inventory(Base):
    __tablename__ = "wh_inventory"

    inventory_id = Column(Integer, primary_key=True, autoincrement=True)

    product_id = Column(Integer, ForeignKey("wh_products.product_id"))
    location_id = Column(Integer, ForeignKey("wh_locations.location_id"))

    quantity = Column(Integer, default=0)

    last_updated = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())

    product = relationship("Product", back_populates="inventory")
    location = relationship("Location", back_populates="inventory")


# ---------------- ORDER HISTORY ----------------
class OrderHistory(Base):
    __tablename__ = "wh_order_history"

    order_id = Column(Integer, primary_key=True, autoincrement=True)
    product_id = Column(Integer, ForeignKey("wh_products.product_id"))
    quantity = Column(Integer)
    order_date = Column(Date)


# ---------------- PICKING LOGS ----------------
class PickingLog(Base):
    __tablename__ = "wh_picking_logs"

    pick_id = Column(Integer, primary_key=True, autoincrement=True)
    product_id = Column(Integer, ForeignKey("wh_products.product_id"))

    employee_name = Column(String(100))
    pick_time_seconds = Column(Integer)
    distance_meters = Column(Numeric(10, 2))
    pick_date = Column(Date)


# ---------------- DEMAND FORECAST ----------------
class DemandForecast(Base):
    __tablename__ = "wh_demand_forecast"

    forecast_id = Column(Integer, primary_key=True, autoincrement=True)
    product_id = Column(Integer, ForeignKey("wh_products.product_id"))

    current_demand = Column(Integer)
    predicted_demand = Column(Integer)
    forecast_date = Column(Date)


# ---------------- AI RECOMMENDATIONS ----------------
class AIRecommendation(Base):
    __tablename__ = "wh_ai_recommendations"

    recommendation_id = Column(Integer, primary_key=True, autoincrement=True)
    product_id = Column(Integer, ForeignKey("wh_products.product_id"))

    current_location = Column(String(20))
    suggested_location = Column(String(20))
    confidence_score = Column(Numeric(5, 2))
    expected_benefit = Column(String(100))
    status = Column(String(20), default="PENDING")


# ---------------- LAYOUT CHANGES ----------------
class LayoutChange(Base):
    __tablename__ = "wh_layout_changes"

    change_id = Column(Integer, primary_key=True, autoincrement=True)
    product_id = Column(Integer, ForeignKey("wh_products.product_id"))

    old_location = Column(String(20))
    new_location = Column(String(20))
    changed_by = Column(String(100))
    changed_date = Column(Date)