document.addEventListener("DOMContentLoaded", () => {
    document.getElementById("rName").textContent = localStorage.getItem("userName");
    document.getElementById("rMobile").textContent = localStorage.getItem("userMobile");
    document.getElementById("rEvent").textContent = localStorage.getItem("eventName");
    document.getElementById("rVenue").textContent = localStorage.getItem("venue");
    document.getElementById("rFood").textContent = localStorage.getItem("foodPrice");
    document.getElementById("rDec").textContent = localStorage.getItem("decPrice");
    document.getElementById("rService").textContent = localStorage.getItem("serviceCharge");
    document.getElementById("rTotal").textContent = localStorage.getItem("totalAmount");
});
