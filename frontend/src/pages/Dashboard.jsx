import { useEffect, useState } from "react";
import API from "../api/api";

function Dashboard() {

    const [data, setData] = useState({});

    useEffect(() => {
        API.get("/dashboard")
            .then((res) => setData(res.data))
            .catch((err) => console.log(err));
    }, []);

    return (
        <div>
            <h2>Dashboard</h2>

            <p>Total Products: {data.total_products}</p>
            <p>Total Customers: {data.total_customers}</p>
            <p>Total Orders: {data.total_orders}</p>
            <p>Low Stock Products: {data.low_stock_products}</p>
        </div>
    );
}

export default Dashboard;