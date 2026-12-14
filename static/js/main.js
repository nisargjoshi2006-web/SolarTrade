// ==========================================
// SOLARTRADE - JAVASCRIPT
// ==========================================

document.addEventListener("DOMContentLoaded", function () {

    console.log("SolarTrade website loaded successfully");

    checkBackendStatus();
    updateCopyrightYear();
    createScrollButton();
    animateFeatureCards();
    setupPasswordToggle();
    setupLoginForm();
    setupPasswordStrength();
    setupRegisterForm();
});


// ==========================================
// BACKEND CONNECTIVITY CHECK
// ==========================================

async function checkBackendStatus() {

    try {

        const response = await fetch("/api/health");

        const data = await response.json();

        if (response.ok && data.status === "ok") {

            console.log("SolarTrade backend is connected");

        } else {

            console.log("Backend is unavailable");

        }

    } catch (error) {

        console.error("Backend connection failed:", error);

    }
}


// ==========================================
// DYNAMIC COPYRIGHT YEAR
// ==========================================

function updateCopyrightYear() {

    const year = new Date().getFullYear();

    const footer = document.querySelector("footer p");

    if (footer) {

        footer.textContent =
            `© ${year} SolarTrade. All rights reserved.`;

    }
}


// ==========================================
// SCROLL TO TOP BUTTON
// ==========================================

function createScrollButton() {

    const button = document.createElement("button");

    button.textContent = "↑";

    button.id = "scrollTopBtn";

    button.setAttribute("aria-label", "Scroll to top");

    document.body.appendChild(button);

    window.addEventListener("scroll", function () {

        if (window.scrollY > 300) {

            button.classList.add("visible");

        } else {

            button.classList.remove("visible");

        }

    });

    button.addEventListener("click", function () {

        window.scrollTo({
            top: 0,
            behavior: "smooth"
        });

    });
}


// ==========================================
// FEATURE CARD ANIMATION
// ==========================================

function animateFeatureCards() {

    const cards = document.querySelectorAll(".feature-card");

    if (!("IntersectionObserver" in window)) {
        return;
    }

    const observer = new IntersectionObserver(
        function (entries) {

            entries.forEach(function (entry) {

                if (entry.isIntersecting) {

                    entry.target.classList.add("show");

                    observer.unobserve(entry.target);

                }

            });

        },
        {
            threshold: 0.15
        }
    );

    cards.forEach(function (card) {

        card.classList.add("animate-card");

        observer.observe(card);

    });
}
// ==========================================
// SHOW AND HIDE PASSWORD
// ==========================================

function setupPasswordToggle() {

    const password = document.getElementById("password");

    const toggleButton =
        document.getElementById("togglePassword");

    if (!password || !toggleButton) {
        return;
    }

    toggleButton.addEventListener("click", function () {

        if (password.type === "password") {

            password.type = "text";

            toggleButton.textContent = "Hide";

            toggleButton.setAttribute(
                "aria-label", "Hide password"
            );

        } else {

            password.type = "password";

            toggleButton.textContent = "Show";

            toggleButton.setAttribute(
                "aria-label", "Show password"
            );

        }

    });

}
// ==========================================
// LOGIN FORM HANDLING
// ==========================================

function setupLoginForm() {

    const form = document.getElementById("loginForm");

    if (!form) {
        return;
    }

    const message = document.getElementById("loginMessage");

    const loginButton =
        document.getElementById("loginButton");

    form.addEventListener("submit", async function (event) {

        event.preventDefault();

        const email =
            document.getElementById("email").value.trim();

        const password =
            document.getElementById("password").value;

        message.textContent = "";
        message.className = "form-message";

        loginButton.disabled = true;
        loginButton.textContent = "Signing In...";

        try {

            const response = await fetch("/api/auth/login", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                credentials: "same-origin",

                body: JSON.stringify({
                    email: email,
                    password: password
                })

            });

            const data = await response.json();

            if (response.ok) {

                message.textContent =
                    "Login successful! Welcome, " +
                    data.full_name;

                message.className =
                    "form-message success";

                console.log("Login successful");

                console.log("User role:", data.role);

                document.getElementById("password").value = "";

            } else {

                message.textContent =
                    data.message || "Login failed";

                message.className =
                    "form-message error";

            }

        } catch (error) {

            message.textContent =
                "Unable to connect to the server.";

            message.className =
                "form-message error";

            console.error("Login request failed:", error);

        } finally {

            loginButton.disabled = false;

            loginButton.textContent = "Sign In";

        }

    });

}
// ==========================================
// PASSWORD STRENGTH CHECKING
// ==========================================

function setupPasswordStrength() {

    const password = document.getElementById("password");

    const strengthBar =
        document.getElementById("strengthBar");

    const strengthText =
        document.getElementById("strengthText");

    if (!password || !strengthBar || !strengthText) {
        return;
    }

    password.addEventListener("input", function () {

        const value = password.value;

        let score = 0;

        if (value.length >= 8) score++;

        if (/[A-Z]/.test(value)) score++;

        if (/[a-z]/.test(value)) score++;

        if (/[0-9]/.test(value)) score++;

        if (/[^A-Za-z0-9\s]/.test(value)) score++;

        strengthBar.style.width = (score * 20) + "%";

        if (value.length === 0) {

            strengthText.textContent = "";

        } else if (value.length < 8 || score <= 2) {

            strengthBar.style.backgroundColor = "#ef4444";

            strengthText.textContent = "Weak password";

            strengthText.className = "strength-weak";

        } else if (score <= 4) {

            strengthBar.style.backgroundColor = "#f59e0b";

            strengthText.textContent = "Medium password";

            strengthText.className = "strength-medium";

        } else {

            strengthBar.style.backgroundColor = "#22c55e";

            strengthText.textContent = "Strong password";

            strengthText.className = "strength-strong";

        }

    });

}
// ==========================================
// REGISTRATION FORM HANDLING
// ==========================================

function setupRegisterForm() {

    const form = document.getElementById("registerForm");

    if (!form) {
        return;
    }

    const message =
        document.getElementById("registerMessage");

    const button =
        document.getElementById("registerButton");

    form.addEventListener("submit", async function (event) {

        event.preventDefault();

        const fullName =
            document.getElementById("fullName").value.trim();

        const email =
            document.getElementById("email").value.trim();

        const phone =
            document.getElementById("phone").value.trim();

        const address =
            document.getElementById("address").value.trim();

        const password =
            document.getElementById("password").value;

        const confirmPassword =
            document.getElementById("confirmPassword").value;

        const role =
            document.querySelector(
                'input[name="role"]:checked'
            ).value;

        message.textContent = "";
        message.className = "form-message";


        // VALIDATE REQUIRED TEXT FIELDS

        if (!fullName || !email || !address) {

            message.textContent =
                "Please complete all required fields.";

            message.className = "form-message error";

            return;
        }


        // VALIDATE PHONE NUMBER

        if (!/^[0-9]{10}$/.test(phone)) {

            message.textContent =
                "Enter a valid 10-digit phone number.";

            message.className = "form-message error";

            return;
        }


        // VALIDATE PASSWORD LENGTH

        if (password.length < 8) {

            message.textContent =
                "Password must contain at least 8 characters.";

            message.className = "form-message error";

            return;
        }


        // CHECK PASSWORD MATCHING

        if (password !== confirmPassword) {

            message.textContent = "Passwords do not match.";

            message.className = "form-message error";

            return;
        }


        // VALIDATE ROLE

        if (!["prosumer", "consumer"].includes(role)) {

            message.textContent = "Invalid account type.";

            message.className = "form-message error";

            return;
        }


        // SEND REGISTRATION REQUEST

        button.disabled = true;
        button.textContent = "Creating Account...";

        let registered = false;

        try {

            const response = await fetch("/api/auth/register", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                credentials: "same-origin",

                body: JSON.stringify({

                    full_name: fullName,
                    email: email,
                    phone: phone,
                    address: address,
                    role: role,
                    password: password

                })

            });

            const data = await response.json();

            if (response.ok) {

                registered = true;

                message.textContent =
                    "Registration successful! Redirecting to login...";

                message.className = "form-message success";

                form.reset();

                document.getElementById("strengthBar")
                    .style.width = "0";

                document.getElementById("strengthText")
                    .textContent = "";

                setTimeout(function () {

                    window.location.href = "/login";

                }, 2000);

            } else {

                message.textContent =
                    data.message || "Registration failed.";

                message.className = "form-message error";

            }

        } catch (error) {

            message.textContent =
                "Unable to connect to the server.";

            message.className = "form-message error";

            console.error("Registration failed:", error);

        } finally {

            if (!registered) {

                button.disabled = false;
                button.textContent = "Create Account";

            }

        }

    });

}