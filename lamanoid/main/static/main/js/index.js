document.addEventListener('DOMContentLoaded', function() {
        const form = document.getElementById('search-form');
        const responseText = document.getElementById('response-text');
        const queryInput = document.getElementById('query-input');
        const submitButton = document.getElementById('submit-button');
        
        form.addEventListener('submit', function(e) {
            e.preventDefault();
            
            const query = queryInput.value.trim();
            if (!query) return;
            
            responseText.innerHTML = '<div class="loading"></div>';
            submitButton.disabled = true;
            
            const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]').value;
            
            fetch('', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/x-www-form-urlencoded',
                    'X-Requested-With': 'XMLHttpRequest',
                    'X-CSRFToken': csrfToken
                },
                body: `query=${encodeURIComponent(query)}&csrfmiddlewaretoken=${encodeURIComponent(csrfToken)}`
            })
            .then(response => {
                if (!response.ok) {
                    throw new Error(`HTTP error! status: ${response.status}`);
                }
                return response.json();
            })
            .then(data => {
                if (data.response) {
                    responseText.innerHTML = data.response.replace(/\n/g, '<br>');
                } else {
                    responseText.textContent = 'Error: No response received';
                }
            })
            .catch(error => {
                console.error('Fetch error:', error);
                responseText.textContent = 'Sorry, there was an error. Please try again.';
            })
            .finally(() => {
                queryInput.value = '';
                submitButton.disabled = false;
                queryInput.focus();
            });
        });
    });