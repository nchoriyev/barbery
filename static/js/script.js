document.addEventListener("scroll", function() {
  const cards = document.querySelectorAll(".fade-in");
  cards.forEach(card => {
    const rect = card.getBoundingClientRect();
    if (rect.top < window.innerHeight - 50) {
      card.style.opacity = 1;
      card.style.transform = "translateY(0)";
    }
  });
});

// for map in index html
var map = L.map('map').setView([41.3111, 69.2797], 13);
        L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
            maxZoom: 19,
            attribution: '© OpenStreetMap'
        }).addTo(map);

        const data = JSON.parse(document.getElementById("barbershops-data").textContent);

        data.forEach(shop => {
            // HTML marker yaratamiz
            const customMarker = L.divIcon({
                className: "barber-marker",
                html: `
                    <div>
                        <img src="${shop.image_url}" alt="${shop.name}">
                        <span>${shop.name}</span>
                    </div>
                `,
                iconSize: [70, 80],
                iconAnchor: [30, 80]
            });

            L.marker([shop.location_lat, shop.location_lng], { icon: customMarker })
                .addTo(map)
                .bindPopup(`<b>${shop.name}</b><br>${shop.address}`);
        });