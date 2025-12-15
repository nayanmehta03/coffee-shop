let cart = [];

function addToCart(id, name, price, image) {
  price = Number(price);
  const item = cart.find(i => i.id === id);

  if (item) item.qty++;
  else cart.push({ id, name, price, image, qty: 1 });

  updateCartUI();
}

function updateQty(id, delta) {
  const item = cart.find(i => i.id === id);
  if (!item) return;

  item.qty += delta;
  if (item.qty <= 0) {
    cart = cart.filter(i => i.id !== id);
  }

  updateCartUI();
}

function updateCartUI() {
  let total = 0;
  let count = 0;

  const list = document.getElementById("mobile-cart-items");
  list.innerHTML = "";

  cart.forEach(item => {
    total += item.price * item.qty;
    count += item.qty;

    list.innerHTML += `
      <div class="cart-item">
        <img src="${item.image}" />
        <div class="cart-info">
          <strong>${item.name}</strong>
          <div class="cart-price">₹${item.price} × ${item.qty}</div>
        </div>
        <div class="qty-controls">
          <button onclick="updateQty('${item.id}', -1)">−</button>
          <span>${item.qty}</span>
          <button onclick="updateQty('${item.id}', 1)">+</button>
        </div>
      </div>
    `;
  });

  document.getElementById("mobile-cart-total").innerText = total.toFixed(2);
  document.getElementById("mobile-cart-total-2").innerText = total.toFixed(2);
  document.getElementById("mobile-cart-count").innerText = `${count} items`;
}

function openMobileCart() {
  document.getElementById("mobile-cart").classList.add("open");
}

function closeMobileCart() {
  document.getElementById("mobile-cart").classList.remove("open");
}

function checkout() {
  fetch("/create-order", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ cart })
  })
  .then(res => res.json())
  .then(data => {
    if (data.redirectUrl) {
      window.location.href = data.redirectUrl;
    } else {
      alert("Payment failed");
    }
  });
}
