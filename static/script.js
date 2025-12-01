document.addEventListener('DOMContentLoaded', () => {
    const analyzeBtn = document.getElementById('analyzeBtn');
    const kronologiInput = document.getElementById('kronologiInput');
    const resultsSection = document.getElementById('resultsSection');
    const resultsList = document.getElementById('resultsList');
    const loading = document.getElementById('loading');

    // Admin elements
    const uploadForm = document.getElementById('uploadForm');

    if (analyzeBtn) {
        analyzeBtn.addEventListener('click', async () => {
            const text = kronologiInput.value.trim();
            if (!text) return;

            loading.classList.remove('hidden');
            resultsSection.classList.add('hidden');
            resultsList.innerHTML = '';

            try {
                const response = await fetch('/api/predict', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({ kronologi: text })
                });

                const data = await response.json();

                if (data.results) {
                    data.results.forEach(result => {
                        const div = document.createElement('div');
                        div.className = 'result-card';
                        div.innerHTML = `
                            <h3>${result.pasal}</h3>
                            <div class="confidence">Tingkat Keyakinan: ${result.confidence}%</div>
                        `;
                        resultsList.appendChild(div);
                    });
                    resultsSection.classList.remove('hidden');
                }
            } catch (error) {
                console.error('Error:', error);
                alert('Terjadi kesalahan saat menganalisis.');
            } finally {
                loading.classList.add('hidden');
            }
        });
    }

    if (uploadForm) {
        uploadForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const fileInput = document.getElementById('csvFile');
            const statusDiv = document.getElementById('uploadStatus');

            if (!fileInput.files[0]) return;

            const formData = new FormData();
            formData.append('file', fileInput.files[0]);

            statusDiv.textContent = 'Uploading and training...';

            try {
                const response = await fetch('/api/retrain', {
                    method: 'POST',
                    body: formData
                });

                const data = await response.json();
                if (response.ok) {
                    statusDiv.textContent = 'Success: ' + data.message;
                    statusDiv.style.color = 'green';
                } else {
                    statusDiv.textContent = 'Error: ' + data.details;
                    statusDiv.style.color = 'red';
                }
            } catch (error) {
                statusDiv.textContent = 'Error: ' + error.message;
                statusDiv.style.color = 'red';
            }
        });
    }
});
