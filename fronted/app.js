async function loadProducts() {
    const res = await fetch("http://127.0.0.1:8000/products");
    const data = await res.json();

    const list = document.getElementById("list");
    list.innerHTML = "";

    data.forEach(item => {
        const li = document.createElement("li");
        li.innerText = item.product_name;
        list.appendChild(li);
    });
}