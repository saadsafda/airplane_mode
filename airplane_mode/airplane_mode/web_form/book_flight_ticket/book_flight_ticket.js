frappe.ready(function() {
    let urlParams = new URLSearchParams(window.location.search);
    let flight = urlParams.get("flight");
    let price = urlParams.get("price");

    if (flight) {
        frappe.web_form.set_value("flight", flight);
    }
    if (price) {
        frappe.web_form.set_value("price", price);
    }
});
