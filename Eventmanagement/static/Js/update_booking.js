document.addEventListener("DOMContentLoaded", () => {

    // Load Old Data
    const eventEl = document.getElementById("updateEvent");
    const foodEl = document.getElementById("updateFood");
    const venueEl = document.getElementById("updateVenue");
    const decorationEl = document.getElementById("updateDecoration");
    const guestEl = document.getElementById("updateguest_count");

    if (eventEl) eventEl.value = localStorage.getItem("eventName") || "";
    if (foodEl) foodEl.value = localStorage.getItem("foodPrice") || "0";
    if (venueEl) venueEl.value = localStorage.getItem("venuePrice") || "";
    if (decorationEl) decorationEl.value = localStorage.getItem("decorationPrice") || "0";
    if (guestEl) guestEl.value = localStorage.getItem("guestCount") || "";

    // Save Updated Data
    document.getElementById("saveUpdate").addEventListener("click", () => {
        if (eventEl) localStorage.setItem("eventName", eventEl.value);
        if (foodEl) localStorage.setItem("foodPrice", foodEl.value);
        if (venueEl) localStorage.setItem("venuePrice", venueEl.value);
        if (decorationEl) localStorage.setItem("decorationPrice", decorationEl.value);
        if (guestEl) localStorage.setItem("guestCount", guestEl.value);

        alert("Booking Updated Successfully!");

        // Go next to summary page
        window.location.href = "/booking";
    });

});
