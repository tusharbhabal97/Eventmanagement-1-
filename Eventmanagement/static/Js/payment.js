document.addEventListener("DOMContentLoaded", () => {

    // Fetch data from localStorage (set from previous pages)
    const name = localStorage.getItem("userName");
    const mobile = localStorage.getItem("userMobile");
    const eventName = localStorage.getItem("eventName");
    const venue = localStorage.getItem("venue");
    const venuePrice = parseInt(localStorage.getItem("venuePrice")) || 0;
    const food = parseInt(localStorage.getItem("foodPrice")) || 0;
    const deco = parseInt(localStorage.getItem("decPrice")) || 0;

    const serviceCharge = Math.round((food + venuePrice + deco) * 0.10);
    const total = food + venuePrice + deco + serviceCharge;

    // Display on page
    document.getElementById("userName").textContent = name;
    document.getElementById("userMobile").textContent = mobile;
    document.getElementById("eventName").textContent = eventName;
    document.getElementById("venue").textContent = venue ? `${venue} (₹${venuePrice})` : `₹${venuePrice}`;
    document.getElementById("foodPrice").textContent = food;
    document.getElementById("decPrice").textContent = deco;
    document.getElementById("serviceCharge").textContent = serviceCharge;
    document.getElementById("totalAmount").textContent = total;
    localStorage.setItem("serviceCharge", String(serviceCharge));
    localStorage.setItem("totalAmount", String(total));
    localStorage.setItem("decPrice", String(deco));



         // Payment Button Action
    document.getElementById("payBtn").addEventListener("click", () => {
        
        const method = document.querySelector('input[name="pay"]:checked');

        if (!method) {
            alert("Please select a payment method!");
            return;
        }

        const paymentMethod = method.value;

       
      
        // Redirect to UPI payment step
        setTimeout(() => {
            window.location.href = "/payment_pay";
        }, 1000);
    });

});
