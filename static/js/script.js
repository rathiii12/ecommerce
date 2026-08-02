// Welcome Message
window.onload = function () {
    console.log("Welcome to HostelHelp");
};

// Confirm before logout
function confirmLogout() {
    return confirm("Are you sure you want to logout?");
}

// Show Success Alert
function showSuccess(message) {
    alert(message);
}

// Form Validation
function validateForm() {

    let inputs = document.querySelectorAll("input[required], textarea[required], select[required]");

    for (let input of inputs) {

        if (input.value.trim() === "") {
            alert("Please fill all required fields.");
            input.focus();
            return false;
        }

    }

    return true;
}

// Search Requests
function searchRequest() {

    let input = document.getElementById("search");

    if (!input) return;

    let filter = input.value.toUpperCase();

    let table = document.getElementById("requestTable");

    if (!table) return;

    let tr = table.getElementsByTagName("tr");

    for (let i = 1; i < tr.length; i++) {

        let td = tr[i].getElementsByTagName("td")[1];

        if (td) {

            let txtValue = td.textContent || td.innerText;

            if (txtValue.toUpperCase().indexOf(filter) > -1) {
                tr[i].style.display = "";
            } else {
                tr[i].style.display = "none";
            }

        }

    }

}