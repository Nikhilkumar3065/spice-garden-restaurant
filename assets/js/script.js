// Spice Garden Restaurant - JavaScript

document.addEventListener("DOMContentLoaded", function () {

    // Mobile navigation

    const toggle = document.getElementById("menuToggle");
    const nav = document.getElementById("navLinks");

    if (toggle && nav) {

        function closeMenu() {

            nav.classList.remove("open");

            toggle.setAttribute(
                "aria-expanded",
                "false"
            );

            toggle.innerHTML = "&#9776;";
        }

        toggle.addEventListener("click", function () {

            const isOpen = nav.classList.toggle("open");

            toggle.setAttribute(
                "aria-expanded",
                String(isOpen)
            );

            toggle.innerHTML = isOpen
                ? "&times;"
                : "&#9776;";

        });

        nav.querySelectorAll("a").forEach(function (link) {

            link.addEventListener("click", closeMenu);

        });

        document.addEventListener("click", function (event) {

            if (
                !nav.contains(event.target) &&
                !toggle.contains(event.target)
            ) {
                closeMenu();
            }

        });

        document.addEventListener("keydown", function (event) {

            if (event.key === "Escape") {
                closeMenu();
            }

        });

        window.addEventListener("resize", function () {

            if (window.innerWidth > 800) {
                closeMenu();
            }

        });

    }


    // Active navigation

    const currentPage =
        window.location.pathname.split("/").pop()
        || "index.html";

    document.querySelectorAll("#navLinks a")
        .forEach(function (link) {

            link.classList.remove("active");
            link.removeAttribute("aria-current");

            if (link.getAttribute("href") === currentPage) {

                link.classList.add("active");
                link.setAttribute("aria-current", "page");

            }

        });


    // Prevent past reservation dates

    const reservationDate =
        document.getElementById("reservationDate");

    if (reservationDate) {

        const today = new Date();

        const year = today.getFullYear();

        const month = String(
            today.getMonth() + 1
        ).padStart(2, "0");

        const day = String(
            today.getDate()
        ).padStart(2, "0");

        reservationDate.min =
            `${year}-${month}-${day}`;

    }


    // Demo reservation form

    const form =
        document.getElementById("reservationForm");

    const formMessage =
        document.getElementById("formMessage");

    if (form && formMessage) {

        form.addEventListener("submit", function (event) {

            event.preventDefault();

            if (!form.checkValidity()) {

                form.reportValidity();
                return;

            }

            formMessage.textContent =
                "Demo reservation submitted successfully. " +
                "No data was sent and no real table was booked.";

            form.reset();

        });

    }

    console.log("Spice Garden initialized successfully.");

});