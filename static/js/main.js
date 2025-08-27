document.addEventListener('DOMContentLoaded', function() {
    // DOM Elements
    const amountInput = document.getElementById('amount');
    const fromCurrencySelect = document.getElementById('from-currency');
    const toCurrencySelect = document.getElementById('to-currency');
    const swapButton = document.getElementById('swap-currencies');
    const convertButton = document.getElementById('convert-btn');
    const resultDiv = document.getElementById('result');
    
    // Result elements
    const fromAmountSpan = document.getElementById('from-amount');
    const fromCurrencyDisplay = document.getElementById('from-currency-display');
    const toAmountSpan = document.getElementById('to-amount');
    const toCurrencyDisplay = document.getElementById('to-currency-display');
    const rateFromSpan = document.getElementById('rate-from');
    const rateToSpan = document.getElementById('rate-to');
    const rateValueSpan = document.getElementById('rate-value');
    const lastUpdatedSpan = document.getElementById('last-updated');
    
    // Event Listeners
    convertButton.addEventListener('click', convertCurrency);
    swapButton.addEventListener('click', swapCurrencies);
    
    // Initialize with default conversion
    convertCurrency();
    
    // Function to convert currency
    async function convertCurrency() {
        const amount = parseFloat(amountInput.value) || 1;
        const fromCurrency = fromCurrencySelect.value;
        const toCurrency = toCurrencySelect.value;
        
        // Show loading state
        convertButton.disabled = true;
        convertButton.innerHTML = '<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Converting...';
        
        try {
            const response = await fetch('/convert', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    amount: amount,
                    from_currency: fromCurrency,
                    to_currency: toCurrency
                })
            });
            
            const data = await response.json();
            
            if (data.success) {
                // Update the UI with the conversion result
                fromAmountSpan.textContent = amount.toLocaleString(undefined, {
                    minimumFractionDigits: 2,
                    maximumFractionDigits: 2
                });
                fromCurrencyDisplay.textContent = fromCurrency;
                toAmountSpan.textContent = data.converted_amount.toLocaleString(undefined, {
                    minimumFractionDigits: 2,
                    maximumFractionDigits: 4
                });
                toCurrencyDisplay.textContent = toCurrency;
                
                // Update rate information
                rateFromSpan.textContent = fromCurrency;
                rateToSpan.textContent = toCurrency;
                rateValueSpan.textContent = data.rate.toFixed(6);
                
                // Update last updated time
                lastUpdatedSpan.textContent = formatDate(new Date());
                
                // Show the result
                resultDiv.classList.remove('d-none');
            } else {
                showError(data.error || 'Failed to convert currency. Please try again.');
            }
        } catch (error) {
            console.error('Error:', error);
            showError('An error occurred while converting. Please try again.');
        } finally {
            // Reset button state
            convertButton.disabled = false;
            convertButton.innerHTML = '<i class="fas fa-exchange-alt me-2"></i> Convert';
        }
    }
    
    // Function to swap currencies
    function swapCurrencies() {
        const tempCurrency = fromCurrencySelect.value;
        fromCurrencySelect.value = toCurrencySelect.value;
        toCurrencySelect.value = tempCurrency;
        
        // Trigger conversion after swap
        convertCurrency();
    }
    
    // Function to show error message
    function showError(message) {
        // You can implement a more sophisticated error display
        alert(message);
    }
    
    // Helper function to format date
    function formatDate(date) {
        return date.toLocaleString('en-US', {
            year: 'numeric',
            month: 'short',
            day: 'numeric',
            hour: '2-digit',
            minute: '2-digit',
            second: '2-digit',
            hour12: true
        });
    }
    
    // Add input validation
    amountInput.addEventListener('input', function() {
        // Ensure the value is a positive number
        if (this.value < 0) {
            this.value = Math.abs(this.value);
        }
    });
    
    // Add keyboard shortcut (Enter key) to trigger conversion
    amountInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            convertCurrency();
        }
    });
    
    // Add event listeners for currency changes
    [fromCurrencySelect, toCurrencySelect].forEach(select => {
        select.addEventListener('change', convertCurrency);
    });
});
