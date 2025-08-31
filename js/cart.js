//cart logic with checkout button

const cartContainer = document.getElementById("cart-container");

function loadCart() {
  const cart = JSON.parse(localStorage.getItem("cart")) || [];

  if (cart.length === 0) {
    cartContainer.innerHTML = "<p>Your cart is empty.</p>";
    return;
  }

  let html = `
    <table>
      <thead>
        <tr>
          <th>Product</th>
          <th>Price</th>
          <th>Quantity</th>
          <th>Subtotal</th>
          <th>Action</th>
        </tr>
      </thead>
      <tbody>
  `;

  let total = 0;

  cart.forEach((item, index) => {
    const subtotal = item.price * item.quantity;
    total += subtotal;

    html += `
      <tr>
        <td>${item.name}</td>
        <td>$${item.price.toFixed(2)}</td>
        <td>
          <input type="number" min="1" value="${item.quantity}" data-index="${index}" class="qty-input" />
        </td>
        <td>$${subtotal.toFixed(2)}</td>
        <td><button data-index="${index}" class="remove-btn">Remove</button></td>
      </tr>
    `;
  });

  html += `
      </tbody>
    </table>
    <h2>Total: $${total.toFixed(2)}</h2>
    <button id="checkout-btn">Proceed to Checkout</button>
  `;

  cartContainer.innerHTML = html;

  // Add event listeners
  document.querySelectorAll(".qty-input").forEach(input => {
    input.addEventListener("change", updateQuantity);
  });

  document.querySelectorAll(".remove-btn").forEach(btn => {
    btn.addEventListener("click", removeItem);
  });

  document.getElementById("checkout-btn").addEventListener("click", () => {
    window.location.href = "checkout.html";
  });
}

function updateQuantity(e) {
  const index = e.target.getAttribute("data-index");
  let newQty = parseInt(e.target.value);

  if (isNaN(newQty) || newQty < 1) {
    newQty = 1;
    e.target.value = 1;
  }

  let cart = JSON.parse(localStorage.getItem("cart")) || [];
  cart[index].quantity = newQty;

  localStorage.setItem("cart", JSON.stringify(cart));
  loadCart();
}

function removeItem(e) {
  const index = e.target.getAttribute("data-index");

  let cart = JSON.parse(localStorage.getItem("cart")) || [];
  cart.splice(index, 1);

  localStorage.setItem("cart", JSON.stringify(cart));
  loadCart();
}

loadCart();
