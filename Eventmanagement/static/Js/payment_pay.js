document.addEventListener("DOMContentLoaded", () => {

    // Load final total
    const total = localStorage.getItem("totalAmount") || 0;
    document.getElementById("totalAmt").textContent = total;

    const confirmBtn = document.getElementById("confirmPay");

    confirmBtn.addEventListener("click", () => {
        const txn = document.getElementById("txn").value.trim();

        if (txn.length < 6) {
            alert("Enter a valid UPI Transaction ID!");
            return;
        }

        alert("Payment Confirmed! Generating receipt...");

        generatePDF();
        
        setTimeout(() => {
            window.location.href = "/success";
        }, 1500);
    });

});


// ---------------------------------------------------------
//       BEAUTIFUL PDF RECEIPT (UPDATED)
// ---------------------------------------------------------
function generatePDF() {
    const { jsPDF } = window.jspdf;
    const pdf = new jsPDF();

    // HEADER
    pdf.setFillColor(230, 230, 250);
    pdf.rect(0, 0, 210, 30, "F");
    pdf.setFontSize(20);
    pdf.setFont("helvetica", "bold");
    pdf.text("EVENT BOOKING RECEIPT", 55, 20);

    // FETCH BOOKING DATA
    const name = localStorage.getItem("userName");
    const mobile = localStorage.getItem("userMobile");
    const eventName = localStorage.getItem("eventName");
    const venue = localStorage.getItem("venue");
    const food = localStorage.getItem("foodPrice");
    const deco = localStorage.getItem("decPrice");
    const service = localStorage.getItem("serviceCharge");
    const total = localStorage.getItem("totalAmount");

    pdf.setFont("helvetica", "normal");
    pdf.setFontSize(12);

    // CUSTOMER INFO BOX
    pdf.setFillColor(245, 245, 245);
    pdf.rect(10, 40, 190, 35, "F");
    pdf.setFont("helvetica", "bold");
    pdf.text("Customer Details:", 15, 50);

    pdf.setFont("helvetica", "normal");
    pdf.text(`Name: ${name}`, 15, 60);
    pdf.text(`Mobile: ${mobile}`, 15, 70);

    // EVENT DETAILS BOX
    pdf.setFillColor(245, 245, 245);
    pdf.rect(10, 85, 190, 45, "F");
    pdf.setFont("helvetica", "bold");
    pdf.text("Event Details:", 15, 95);

    pdf.setFont("helvetica", "normal");
    pdf.text(`Event Name: ${eventName}`, 15, 105);
    pdf.text(`Venue: ${venue}`, 15, 115);

    // PRICE DETAILS BOX
    pdf.setFillColor(240, 255, 240);
    pdf.rect(10, 140, 190, 65, "F");

    pdf.setFont("helvetica", "bold");
    pdf.text("Price Breakdown:", 15, 150);

    pdf.setFont("helvetica", "normal");
    pdf.text(`Food Price:`, 15, 165);
    pdf.text(`₹${food}`, 170, 165, { align: "right" });

    pdf.text(`Decoration Price:`, 15, 175);
    pdf.text(`₹${deco}`, 170, 175, { align: "right" });

    pdf.text(`Service Charge:`, 15, 185);
    pdf.text(`₹${service}`, 170, 185, { align: "right" });

    // TOTAL SECTION
    pdf.setDrawColor(0);
    pdf.setLineWidth(0.5);
    pdf.line(10, 200, 200, 200);

    pdf.setFontSize(16);
    pdf.setFont("helvetica", "bold");
    pdf.text(`TOTAL PAID:`, 15, 215);
    pdf.text(`₹${total}`, 170, 215, { align: "right" });

    // FOOTER
    pdf.setFontSize(11);
    pdf.setFont("helvetica", "italic");
    pdf.text("Thank you for booking with us!", 70, 260);
    pdf.text("This is a computer-generated receipt.", 60, 268);

    // DOWNLOAD PDF
    pdf.save("Event_Payment_Receipt.pdf");
}
