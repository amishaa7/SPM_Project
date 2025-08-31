const productList = document.getElementById("product-list");
const searchInput = document.getElementById("search-input");

function loadProducts(productsToLoad) {
  productList.innerHTML = ''; // Clear current products

  productsToLoad.forEach((product) => {
    const card = document.createElement("div");
    card.className = "product-card";
    card.innerHTML = `
      <img src="${product.image}" alt="${product.name}" />
      <h3>${product.name}</h3>
      <p>Price: $${product.price.toFixed(2)}</p>
      <button onclick="addToCart(${product.id})">Add to Cart</button>
    `;
    productList.appendChild(card);
  });
}

function addToCart(id) {
  let cart = JSON.parse(localStorage.getItem("cart")) || [];
  const item = products.find((p) => p.id === id);
  const exists = cart.find((c) => c.id === id);
  if (exists) {
    exists.quantity += 1;
  } else {
    cart.push({ ...item, quantity: 1 });
  }
  localStorage.setItem("cart", JSON.stringify(cart));
  alert(`${item.name} added to cart!`);
}

searchInput.addEventListener('input', function () {
  const query = this.value.toLowerCase();
  const filtered = products.filter(p =>
    p.name.toLowerCase().includes(query)
  );
  loadProducts(filtered);
});

// Initial load of all products
loadProducts(products);
