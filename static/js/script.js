document.addEventListener("DOMContentLoaded", function () {
    const menuToggle = document.querySelector(".kv-menu-toggle");
    const navigation = document.getElementById("primary-navigation");

    function closeNavigation() {
        if (!menuToggle || !navigation) {
            return;
        }

        menuToggle.setAttribute("aria-expanded", "false");
        menuToggle.setAttribute("aria-label", "Open navigation");
        navigation.classList.remove("is-open");
    }

    if (menuToggle && navigation) {
        menuToggle.addEventListener("click", function () {
            const isOpen = menuToggle.getAttribute("aria-expanded") === "true";
            menuToggle.setAttribute("aria-expanded", String(!isOpen));
            menuToggle.setAttribute("aria-label", isOpen ? "Open navigation" : "Close navigation");
            navigation.classList.toggle("is-open", !isOpen);
        });

        navigation.querySelectorAll("a").forEach(function (link) {
            link.addEventListener("click", closeNavigation);
        });

        document.addEventListener("keydown", function (event) {
            if (event.key === "Escape") {
                closeNavigation();
            }
        });
    }

    const controls = [
        {
            range: document.getElementById("home-price-range"),
            number: document.getElementById("home-price-number"),
            decimals: 0
        },
        {
            range: document.getElementById("down-payment-range"),
            number: document.getElementById("down-payment-number"),
            decimals: 0
        },
        {
            range: document.getElementById("interest-rate-range"),
            number: document.getElementById("interest-rate-number"),
            decimals: 2
        }
    ];

    if (controls.some(function (control) {
        return !control.range || !control.number;
    })) {
        return;
    }

    const escrowToggle = document.getElementById("include-escrow");
    if (!escrowToggle) {
        return;
    }

    const currency = new Intl.NumberFormat("en-US", {
        style: "currency",
        currency: "USD",
        maximumFractionDigits: 0
    });
    let loanTerm = 30;

    function clamp(value, min, max) {
        return Math.min(Math.max(value, min), max);
    }

    function readNumber(control) {
        const value = Number(control.number.value);
        const min = Number(control.number.min);
        const max = Number(control.number.max);
        return clamp(Number.isFinite(value) ? value : min, min, max);
    }

    function updateControl(control, source) {
        if (source === control.number && source.value.trim() === "") {
            return;
        }

        const value = clamp(
            Number(source.value),
            Number(control.number.min),
            Number(control.number.max)
        );
        control.number.value = value.toFixed(control.decimals);
        control.range.value = String(value);
        updateEstimate();
    }

    function updateEstimate() {
        const price = readNumber(controls[0]);
        const downPaymentPercent = readNumber(controls[1]);
        const annualRate = readNumber(controls[2]) / 100;
        const loanAmount = price * (1 - downPaymentPercent / 100);
        const monthlyRate = annualRate / 12;
        const months = loanTerm * 12;
        const principalAndInterest = monthlyRate === 0
            ? loanAmount / months
            : loanAmount * monthlyRate / (1 - Math.pow(1 + monthlyRate, -months));
        const escrow = escrowToggle.checked ? price * 0.015 / 12 : 0;
        const total = principalAndInterest + escrow;
        const principalShare = total > 0 ? principalAndInterest / total * 100 : 100;
        const escrowShare = total > 0 ? escrow / total * 100 : 0;

        document.getElementById("monthly-total").textContent = currency.format(total);
        document.getElementById("principal-amount").textContent = currency.format(principalAndInterest);
        document.getElementById("escrow-amount").textContent = currency.format(escrow);
        document.getElementById("estimate-term").textContent = "over " + loanTerm + " years";

        const principalBar = document.getElementById("principal-bar");
        const escrowBar = document.getElementById("escrow-bar");
        principalBar.style.width = principalShare + "%";
        escrowBar.style.width = escrowShare + "%";
        escrowBar.hidden = escrow === 0;
        document.querySelector(".kv-breakdown").setAttribute(
            "aria-label",
            "Principal and interest " + currency.format(principalAndInterest) +
            " monthly; taxes and insurance " + currency.format(escrow) + " monthly"
        );
    }

    controls.forEach(function (control) {
        control.range.addEventListener("input", function () {
            updateControl(control, control.range);
        });
        control.number.addEventListener("input", function () {
            updateControl(control, control.number);
        });
        control.number.addEventListener("change", function () {
            control.number.value = readNumber(control).toFixed(control.decimals);
            updateEstimate();
        });
    });

    document.querySelectorAll("[data-term]").forEach(function (button) {
        button.addEventListener("click", function () {
            loanTerm = Number(button.dataset.term);
            document.querySelectorAll("[data-term]").forEach(function (termButton) {
                termButton.setAttribute("aria-pressed", String(termButton === button));
            });
            updateEstimate();
        });
    });

    escrowToggle.addEventListener("change", updateEstimate);
    updateEstimate();
});
