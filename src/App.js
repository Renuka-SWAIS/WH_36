import { useEffect, useState } from "react";
import axios from "axios";
import "./styles.css";

const API_URL = process.env.REACT_APP_API_URL;

function App() {
  const [products, setProducts] = useState([]);
  const [dashboard, setDashboard] = useState({});
  const [recommendations, setRecommendations] = useState([]);
  const [locations, setLocations] = useState([]);
  const [activePage, setActivePage] = useState("dashboard");
  const [layoutData, setLayoutData] = useState([]);
  const [inventory, setInventory] = useState([]);

  useEffect(() => {
  loadProducts();
  loadDashboard();
  loadRecommendations();
  loadLocations();
  loadLayout();
  loadInventory();
}, []);

  const loadProducts = async () => {
    try {
       const res = await axios.get(
  `${API_URL}/products`
);
      setProducts(res.data);
    } catch (err) {
      console.error("Products Error:", err);
    }
  };

  const loadDashboard = async () => {
    try {
      const res = await axios.get(
  `${API_URL}/dashboard`
);
      setDashboard(res.data);
    } catch (err) {
      console.error("Dashboard Error:", err);
    }
  };

  const loadRecommendations = async () => {
    try {
      const res = await axios.get(
       `${API_URL}/ai/optimize`
      );
      setRecommendations(res.data);
    } catch (err) {
      console.error("AI Error:", err);
    }
  };

  const loadLocations = async () => {
    try {
      const res = await axios.get(
        `${API_URL}/locations`
      );
      setLocations(res.data);
    } catch (err) {
      console.error("Locations Error:", err);
    }

  };
  

   const loadInventory = async () => {
  try {
    const res = await axios.get(
     `${API_URL}/inventory`
    );

    setInventory(res.data);
  } catch (err) {
    console.error("Inventory Error:", err);
  }
};
  const loadLayout = async () => {
  try {
    const res = await axios.get(
     `${API_URL}/warehouse/layout`
    );

    setLayoutData(res.data);
  } catch (err) {
    console.error("Layout Error:", err);
  }
};

  return (
    <div className="layout">

      {/* Sidebar */}
      <aside className="sidebar">
        <h2>  SWAIS-VANIJYA</h2>
        <h4>Swais Demo Warehouse</h4>

        <ul>
  <li onClick={() => setActivePage("dashboard")}>
    📊 Dashboard
  </li>

  <li onClick={() => setActivePage("products")}>
    📦 Products
  </li>

  <li onClick={() => setActivePage("inventory")}>
    📊 Inventory
  </li>

  <li onClick={() => setActivePage("locations")}>
    🏭 Locations
  </li>

  <li onClick={() => setActivePage("heatmap")}>
    🔥 Heatmap
  </li>

  <li onClick={() => setActivePage("layoutai")}>
    🤖 AI Optimization
  </li>
</ul>
      </aside>

      {/* Main Content */}
      <main className="main">

        {/* DASHBOARD */}
        {activePage === "dashboard" && (
          <>
            <div className="header">
              <h1>Warehouse Layout Optimization AI</h1>
              <p>
                AI-powered warehouse intelligence dashboard
              </p>
            </div>

            <div className="cards">

              <div className="card">
                <h3>Total Products</h3>
                <h2>{dashboard.total_products || 0}</h2>
              </div>

              <div className="card">
                <h3>Categories</h3>
                <h2>{dashboard.total_categories || 0}</h2>
              </div>

              <div className="card">
                <h3>Inventory</h3>
                <h2>{dashboard.total_inventory || 0}</h2>
              </div>

              <div className="card">
                <h3>Utilization</h3>
                <h2>
                  {dashboard.warehouse_utilization || 0}%
                </h2>
              </div>

              <div className="card">
                <h3>Avg Pick Time</h3>
                <h2>
                  {dashboard.avg_pick_time || 0}s
                </h2>
              </div>

              <div className="card">
                <h3>Avg Distance</h3>
                <h2>
                  {dashboard.avg_distance || 0}m
                </h2>
              </div>

              <div className="card">
                <h3>AI Suggestions</h3>
                <h2>{recommendations.length}</h2>
              </div>

              <div className="card">
                <h3>Status</h3>
                <h2>Active</h2>
              </div>

            </div>

           

            {/* AI RECOMMENDATIONS */}

            <div className="recommendations">

              <h2>
                Latest AI Recommendations
              </h2>

              {recommendations.map((rec, index) => (

                <div
                  key={index}
                  className="recommendation"
                >

                  <h3>
                    Product ID:
                    {rec.product_id}
                  </h3>

                  <p>
                    Current Demand:
                    {rec.current_demand}
                  </p>

                  <p>
                    Predicted Demand:
                    {rec.predicted_demand}
                  </p>

                  <p>
                    Suggested Location:
                    {rec.suggested_location}
                  </p>

                  <p>
                    Confidence:
                    {rec.confidence}%
                  </p>

                  <p>
                    {rec.reason}
                  </p>

                </div>

              ))}

            </div>

          </>
        )}

        {/* PRODUCTS */}

        {activePage === "products" && (

          <div className="table-container">

            <h2>📦 Product Inventory</h2>

            <table>

              <thead>
                <tr>
                  <th>SKU</th>
                  <th>Product</th>
                  <th>Category</th>
                  <th>Weight</th>
                </tr>
              </thead>

              <tbody>

                {products.map((p) => (

                  <tr key={p.product_id}>
                    <td>{p.sku_code}</td>
                    <td>{p.product_name}</td>
                    <td>{p.category}</td>
                    <td>{p.weight}</td>
                  </tr>

                ))}

              </tbody>

            </table>

          </div>

        )}
{/* INVENTORY */}

{activePage === "inventory" && (

  <div className="table-container">

    <h2>📊 Inventory Management</h2>

    <table>

      <thead>
        <tr>
          <th>Inventory ID</th>
          <th>Product ID</th>
          <th>Location ID</th>
          <th>Quantity</th>
        </tr>
      </thead>

      <tbody>

        {inventory.map((item) => (

          <tr key={item.inventory_id}>
            <td>{item.inventory_id}</td>
            <td>{item.product_id}</td>
            <td>{item.location_id}</td>
            <td>{item.quantity}</td>
          </tr>

        ))}

      </tbody>

    </table>

  </div>

)}

{/* LOCATIONS */}

{activePage === "locations" && (

  <div className="table-container">

    <h2>🏭 Warehouse Locations</h2>

    <table>

      <thead>
        <tr>
          <th>Rack</th>
          <th>Shelf</th>
          <th>Capacity</th>
          <th>Occupied</th>
          <th>Utilization</th>
        </tr>
      </thead>

      <tbody>

        {locations.map((loc) => (

          <tr key={loc.location_id}>

            <td>{loc.rack_no}</td>

            <td>{loc.shelf_no}</td>

            <td>{loc.capacity}</td>

            <td>{loc.occupied_capacity}</td>

            <td>{loc.utilization}%</td>

          </tr>

        ))}

      </tbody>

    </table>

  </div>

)}
        {/* HEATMAP PAGE */}

{activePage === "heatmap" && (

  <div className="heatmap-page">

    <h2>🔥 Warehouse Heatmap</h2>

    <div className="heatmap-grid">

      {locations.map((loc) => (

  <div
    key={loc.location_id}
    className={
      loc.utilization > 85
        ? "rack high"
        : loc.utilization > 60
        ? "rack medium"
        : "rack low"
    }
  >

    <h3>{loc.rack_no}</h3>

    <p>{loc.utilization}%</p>

    <small>Shelf {loc.shelf_no}</small>

  </div>

))}

    </div>

  </div>

)}
         {/* WAREHOUSE LAYOUT */}

        {activePage === "layout" && (

          <div className="layout-page">

            <h2>🏗 Warehouse Layout</h2>

            <div className="zone-container">

              {layoutData.map((rack, index) => (

                <div
                  key={index}
                  className={`rack-card ${
                    rack.utilization > 80
                      ? "high"
                      : rack.utilization > 50
                      ? "medium"
                      : "low"
                  }`}
                >

                  <h3>{rack.rack}</h3>

                  <p>{rack.zone}</p>

                  <p>
                    Utilization: {rack.utilization}%
                  </p>

                  <small>
                    Shelf: {rack.shelf}
                  </small>

                </div>

              ))}

            </div>

          </div>

        )}

        {/* AI PAGE */}

        {activePage === "layoutai" && (

          <div className="recommendations">

            <h2>
              🤖 AI Layout Recommendations
            </h2>

            {recommendations.map((rec, index) => (

              <div
                key={index}
                className="recommendation"
              >

                <h3>
                  Product ID:
                  {rec.product_id}
                </h3>

                <p>
                  Current Demand:
                  {rec.current_demand}
                </p>

                <p>
                  Predicted Demand:
                  {rec.predicted_demand}
                </p>

                <p>
                  Suggested Rack:
                  {rec.suggested_location}
                </p>

                <p>
                  Confidence:
                  {rec.confidence}%
                </p>

                <p>
                  {rec.reason}
                </p>

              </div>

            ))}

          </div>

        )}

        {/* REPORTS */}

        {activePage === "reports" && (

          <div className="table-container">

            <h2>📈 Reports</h2>

            <p>
              Demand Forecast Analytics
            </p>

            <p>
              Picking Efficiency Reports
            </p>

            <p>
              Warehouse Utilization Reports
            </p>

            <p>
              AI Optimization Reports
            </p>

          </div>

        )}

      </main>

    </div>
  );
}



export default App;