
const API_URL = "http://127.0.0.1:8000";

// Display messages on the webpage
function showMessage(message) {
    document.getElementById("message").textContent =
        typeof message === "string"
            ? message
            : JSON.stringify(message, null, 2);
}

// Get saved JWT token
function getToken() {
    return localStorage.getItem("access_token");
}

// Common function to call backend APIs
async function apiRequest(endpoint, method = "GET", data = null, authenticated = false) {
    const headers = {};

    if (data !== null) {
        headers["Content-Type"] = "application/json";
    }

    if (authenticated) {
        const token = getToken();

        if (!token) {
            throw new Error("Please login first.");
        }

        headers["Authorization"] = `Bearer ${token}`;
    }

    const options = {
        method: method,
        headers: headers
    };

    if (data !== null) {
        options.body = JSON.stringify(data);
    }

    const response = await fetch(API_URL + endpoint, options);

    const result = await response.json();

    if (!response.ok) {
        throw new Error(result.detail || "Something went wrong.");
    }

    return result;
}


// 1. User Registration
document.getElementById("registerForm").addEventListener("submit", async function(event) {
    event.preventDefault();

    try {
        const userData = {
            name: document.getElementById("registerName").value,
            email: document.getElementById("registerEmail").value,
            password: document.getElementById("registerPassword").value
        };

        const result = await apiRequest(
            "/auth/register",
            "POST",
            userData
        );

        showMessage(result);
        this.reset();

    } catch (error) {
        showMessage(error.message);
    }
});


// 2. User Login
document.getElementById("loginForm").addEventListener("submit", async function(event) {
    event.preventDefault();

    try {
        const loginData = {
            email: document.getElementById("loginEmail").value,
            password: document.getElementById("loginPassword").value
        };

        const result = await apiRequest(
            "/auth/login",
            "POST",
            loginData
        );

        localStorage.setItem("access_token", result.access_token);

        showMessage("Login successful!");
        this.reset();

    } catch (error) {
        showMessage(error.message);
    }
});


// 3. Logout
document.getElementById("logoutButton").addEventListener("click", function() {
    localStorage.removeItem("access_token");
    showMessage("Logged out successfully.");
});


// Get Account ID
function getAccountId() {
    const accountId = document.getElementById("accountId").value;

    if (!accountId || Number(accountId) <= 0) {
        throw new Error("Please enter a valid Account ID.");
    }

    return accountId;
}


// 4. Create Bank Account
document.getElementById("createAccountButton").addEventListener("click", async function() {
    try {
        const result = await apiRequest(
            "/accounts/",
            "POST",
            null,
            true
        );

        document.getElementById("accountId").value = result.id;

        showMessage(result);

    } catch (error) {
        showMessage(error.message);
    }
});


// 5. View Account Details
document.getElementById("accountDetailsButton").addEventListener("click", async function() {
    try {
        const accountId = getAccountId();

        const result = await apiRequest(
            `/accounts/${accountId}`,
            "GET",
            null,
            true
        );

        showMessage(result);

    } catch (error) {
        showMessage(error.message);
    }
});


// 6. Check Balance
document.getElementById("balanceButton").addEventListener("click", async function() {
    try {
        const accountId = getAccountId();

        const result = await apiRequest(
            `/accounts/${accountId}/balance`,
            "GET",
            null,
            true
        );

        showMessage(result);

    } catch (error) {
        showMessage(error.message);
    }
});


// 7. Deposit Money
document.getElementById("depositForm").addEventListener("submit", async function(event) {
    event.preventDefault();

    try {
        const accountId = getAccountId();
        const amount = document.getElementById("depositAmount").value;

        const result = await apiRequest(
            `/transactions/deposit?account_id=${accountId}`,
            "POST",
            { amount: amount },
            true
        );

        showMessage(result);
        this.reset();

    } catch (error) {
        showMessage(error.message);
    }
});


// 8. Withdraw Money
document.getElementById("withdrawForm").addEventListener("submit", async function(event) {
    event.preventDefault();

    try {
        const accountId = getAccountId();
        const amount = document.getElementById("withdrawAmount").value;

        const result = await apiRequest(
            `/transactions/withdraw?account_id=${accountId}`,
            "POST",
            { amount: amount },
            true
        );

        showMessage(result);
        this.reset();

    } catch (error) {
        showMessage(error.message);
    }
});


// 9. Transaction History
document.getElementById("historyButton").addEventListener("click", async function() {
    try {
        const accountId = getAccountId();

        const transactions = await apiRequest(
            `/transactions/${accountId}`,
            "GET",
            null,
            true
        );

        const container = document.getElementById("transactionHistory");
        container.replaceChildren();

        if (transactions.length === 0) {
            container.textContent = "No transactions found.";
            return;
        }

        const table = document.createElement("table");
        const header = table.createTHead();
        const headerRow = header.insertRow();

        ["Transaction ID", "Type", "Amount", "Date"].forEach(function(title) {
            const th = document.createElement("th");
            th.textContent = title;
            headerRow.appendChild(th);
        });

        const body = table.createTBody();

        transactions.forEach(function(transaction) {
            const row = body.insertRow();

            [
                transaction.id,
                transaction.transaction_type,
                transaction.amount,
                transaction.created_at
            ].forEach(function(value) {
                const cell = row.insertCell();
                cell.textContent = value;
            });
        });

        container.appendChild(table);
        showMessage("Transaction history loaded successfully.");

    } catch (error) {
        showMessage(error.message);
    }
});
