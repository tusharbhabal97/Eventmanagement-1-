document.addEventListener("DOMContentLoaded", () => {

    let eventName = localStorage.getItem("eventName") || "Not Selected";
    let foodPrice = Number(localStorage.getItem("foodPrice")) || 0;
    let venuePrice = Number(localStorage.getItem("venuePrice")) || 0;
    let decorationPrice = Number(localStorage.getItem("decorationPrice")) || 0;
    let serviceCharge = Number(localStorage.getItem("serviceCharge")) || 500;

    document.getElementById("eventName").value = eventName;
    document.getElementById("foodPrice").value = foodPrice;
    document.getElementById("venuePrice").value = venuePrice;
    document.getElementById("decorationPrice").value = decorationPrice;
    document.getElementById("serviceCharge").value = serviceCharge;

    let total = foodPrice + venuePrice + decorationPrice + serviceCharge;
    document.getElementById("totalPrice").textContent = total;

    const bookingForm = document.getElementById("bookingForm");
    bookingForm.addEventListener("submit", () => {
        localStorage.setItem("userName", document.getElementById("name").value || "");
        localStorage.setItem("userMobile", document.getElementById("mobile").value || "");
        localStorage.setItem("eventName", document.getElementById("eventName").value || "");
        localStorage.setItem("foodPrice", document.getElementById("foodPrice").value || "0");
        localStorage.setItem("venuePrice", document.getElementById("venuePrice").value || "0");
        localStorage.setItem("decorationPrice", document.getElementById("decorationPrice").value || "0");
        localStorage.setItem("decPrice", document.getElementById("decorationPrice").value || "0");
        localStorage.setItem("serviceCharge", document.getElementById("serviceCharge").value || "0");
        localStorage.setItem("totalAmount", String(total));
    });


    // UPDATE BOOKING
    document.getElementById("updateBtn").addEventListener("click", () => {
        window.location.href = "/update_booking";
    });

    // DELETE ORDER
    document.getElementById("deleteBtn").addEventListener("click", () => {
        if (confirm("Delete your order?")) {
            localStorage.clear();
            alert("Order Deleted.");
            location.reload();
        }
    });

});
