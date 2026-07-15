// Credit Shield AI - Frontend Controller

document.addEventListener('DOMContentLoaded', () => {
    // Current date display
    const dateOptions = { year: 'numeric', month: 'long', day: 'numeric' };
    document.getElementById('current-date').innerText = new Date().toLocaleDateString('en-US', dateOptions);

    // Global state
    let activeModelInfo = null;
    let comparisonChartInstance = null;

    // --- TAB NAVIGATION ---
    const navButtons = document.querySelectorAll('.nav-btn');
    const tabContents = document.querySelectorAll('.tab-content');
    const pageTitle = document.getElementById('page-title');
    const pageSubtitle = document.getElementById('page-subtitle');

    const tabMetadata = {
        'dashboard-tab': { title: 'Insights Dashboard', subtitle: 'Historical performance and machine learning metrics comparison' },
        'analyst-tab': { title: 'Analyst Screening Portal', subtitle: 'Demographic and financial risk profile evaluation' },
        'customer-tab': { title: 'Eligibility Self-Check', subtitle: 'Estimate credit card qualification status instantly' },
        'compliance-tab': { title: 'Compliance Batch screening', subtitle: 'Screen batch portfolios for credit delinquency risks' }
    };

    navButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            const targetTab = btn.getAttribute('data-tab');
            
            // Toggle active buttons
            navButtons.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            
            // Toggle active tabs
            tabContents.forEach(tab => {
                if (tab.id === targetTab) {
                    tab.classList.add('active');
                } else {
                    tab.classList.remove('active');
                }
            });

            // Update title header
            if (tabMetadata[targetTab]) {
                pageTitle.innerText = tabMetadata[targetTab].title;
                pageSubtitle.innerText = tabMetadata[targetTab].subtitle;
            }
        });
    });

    // --- LOAD MODEL METRICS AND INSIGHTS ---
    function fetchModelMetrics() {
        fetch('/api/model-info')
            .then(res => res.json())
            .then(data => {
                if (data.status === 'success') {
                    activeModelInfo = data;
                    
                    // Update Active Model Badges
                    document.getElementById('active-model-name').innerText = data.active_model;
                    document.getElementById('active-model-name').title = data.active_model;

                    // Compute top metrics for dashboard
                    let maxAcc = 0;
                    let maxAuc = 0;
                    Object.values(data.all_metrics).forEach(m => {
                        if (m.Accuracy > maxAcc) maxAcc = m.Accuracy;
                        if (m['ROC AUC'] > maxAuc) maxAuc = m['ROC AUC'];
                    });

                    document.getElementById('best-accuracy').innerText = `${(maxAcc * 100).toFixed(1)}%`;
                    document.getElementById('best-auc').innerText = maxAuc.toFixed(3);

                    // Render interactive chart
                    renderComparisonChart(data.all_metrics);
                } else {
                    showNotification('Error loading model metrics: ' + data.message, 'error');
                }
            })
            .catch(err => {
                console.error('Error fetching model info:', err);
                showNotification('Model loading in progress... Training starts automatically.', 'info');
                // Poll again in 5 seconds if not ready
                setTimeout(fetchModelMetrics, 6000);
            });
    }

    function renderComparisonChart(metrics) {
        const ctx = document.getElementById('metricsComparisonChart').getContext('2d');
        
        const models = Object.keys(metrics);
        const accuracyData = models.map(m => (metrics[m].Accuracy * 100).toFixed(1));
        const precisionData = models.map(m => (metrics[m].Precision * 100).toFixed(1));
        const recallData = models.map(m => (metrics[m].Recall * 100).toFixed(1));
        const f1Data = models.map(m => (metrics[m]['F1-Score'] * 100).toFixed(1));
        const aucData = models.map(m => (metrics[m]['ROC AUC'] * 100).toFixed(1));

        if (comparisonChartInstance) {
            comparisonChartInstance.destroy();
        }

        comparisonChartInstance = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: models,
                datasets: [
                    { label: 'Accuracy', data: accuracyData, backgroundColor: '#10b981' },
                    { label: 'Precision', data: precisionData, backgroundColor: '#3b82f6' },
                    { label: 'Recall', data: recallData, backgroundColor: '#f59e0b' },
                    { label: 'F1-Score', data: f1Data, backgroundColor: '#8b5cf6' },
                    { label: 'ROC AUC', data: aucData, backgroundColor: '#06b6d4' }
                ]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: {
                    y: {
                        min: 40,
                        max: 100,
                        grid: { color: 'rgba(255, 255, 255, 0.05)' },
                        ticks: { color: '#94a3b8', callback: value => value + '%' }
                    },
                    x: {
                        grid: { display: false },
                        ticks: { color: '#94a3b8' }
                    }
                },
                plugins: {
                    legend: {
                        labels: { color: '#f8fafc', font: { family: 'Inter', size: 11 } }
                    },
                    tooltip: {
                        callbacks: { label: context => ` ${context.dataset.label}: ${context.raw}%` }
                    }
                }
            }
        });
    }

    // --- FORM AUTO-FILLS ---
    const fillApprovedBtn = document.getElementById('fill-approved-profile');
    const fillRejectedBtn = document.getElementById('fill-rejected-profile');

    fillApprovedBtn.addEventListener('click', () => {
        document.getElementById('gender').value = 'F';
        document.getElementById('age').value = '42';
        document.getElementById('family_status').value = 'Married';
        document.getElementById('children').value = '0';
        document.getElementById('fam_members').value = '2';
        document.getElementById('education').value = 'Higher education';
        document.getElementById('own_car').value = 'Y';
        document.getElementById('own_realty').value = 'Y';
        document.getElementById('housing').value = 'House / apartment';
        document.getElementById('income').value = '220000';
        document.getElementById('income_type').value = 'Commercial associate';
        document.getElementById('years_employed').value = '8';
        document.getElementById('occupation').value = 'Managers';
        document.getElementById('work_phone').checked = false;
        document.getElementById('phone').checked = true;
        document.getElementById('email').checked = true;
        showNotification('Safe profile pre-filled.', 'success');
    });

    fillRejectedBtn.addEventListener('click', () => {
        document.getElementById('gender').value = 'M';
        document.getElementById('age').value = '22';
        document.getElementById('family_status').value = 'Single / not married';
        document.getElementById('children').value = '3';
        document.getElementById('fam_members').value = '4';
        document.getElementById('education').value = 'Lower secondary';
        document.getElementById('own_car').value = 'N';
        document.getElementById('own_realty').value = 'N';
        document.getElementById('housing').value = 'Rented apartment';
        document.getElementById('income').value = '35000';
        document.getElementById('income_type').value = 'Working';
        document.getElementById('years_employed').value = '0.5';
        document.getElementById('occupation').value = 'Laborers';
        document.getElementById('work_phone').checked = false;
        document.getElementById('phone').checked = false;
        document.getElementById('email').checked = false;
        showNotification('High-risk profile pre-filled.', 'warning');
    });

    // --- ANALYST SCREENING FORM SUBMISSION ---
    const analystForm = document.getElementById('analyst-form');
    const resultEmpty = document.getElementById('analyst-result-empty');
    const resultDisplay = document.getElementById('analyst-result-display');

    analystForm.addEventListener('submit', (e) => {
        e.preventDefault();
        
        const formData = new FormData(analystForm);
        const data = {};
        formData.forEach((val, key) => {
            data[key] = val;
        });

        // Add checkbox values explicitly
        data['work_phone'] = document.getElementById('work_phone').checked ? 1 : 0;
        data['phone'] = document.getElementById('phone').checked ? 1 : 0;
        data['email'] = document.getElementById('email').checked ? 1 : 0;

        // Show spinner / loading state
        resultEmpty.innerHTML = `
            <div class="empty-state">
                <i class="fa-solid fa-spinner fa-spin font-large text-glow"></i>
                <h4>Model Query In Progress</h4>
                <p>Computing classification weights and risk bounds...</p>
            </div>
        `;
        resultEmpty.classList.remove('hidden');
        resultDisplay.classList.add('hidden');

        fetch('/api/predict', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        })
        .then(res => res.json())
        .then(resData => {
            if (resData.status === 'success') {
                resultEmpty.classList.add('hidden');
                resultDisplay.classList.remove('hidden');

                // Set outcome badge
                const badge = document.getElementById('decision-badge');
                const badgeIcon = document.getElementById('decision-icon');
                const badgeText = document.getElementById('decision-text');

                badge.className = 'decision-badge'; // reset
                if (resData.prediction === 'Approved') {
                    badge.classList.add('approved');
                    badgeIcon.className = 'fa-solid fa-circle-check';
                    badgeText.innerText = 'APPROVED';
                } else {
                    badge.classList.add('rejected');
                    badgeIcon.className = 'fa-solid fa-circle-xmark';
                    badgeText.innerText = 'REJECTED';
                }

                // Update score numbers and gauge
                const scoreVal = document.getElementById('gauge-score-val');
                scoreVal.innerText = resData.credit_score;

                const scorePercent = ((resData.credit_score - 300) / 550) * 100;
                const gaugeBar = document.getElementById('gauge-bar-fill');
                gaugeBar.style.width = `${scorePercent}%`;
                
                gaugeBar.className = 'gauge-bar';
                if (resData.prediction === 'Approved') {
                    gaugeBar.classList.add('approved');
                } else {
                    if (scorePercent > 40) {
                        gaugeBar.classList.add('warning');
                    } else {
                        gaugeBar.classList.add('rejected');
                    }
                }

                // Update detail text fields
                document.getElementById('result-approve-prob').innerText = `${(resData.approval_probability * 100).toFixed(2)}%`;
                document.getElementById('result-reject-prob').innerText = `${(resData.rejection_probability * 100).toFixed(2)}%`;
                
                const tierVal = document.getElementById('result-risk-tier');
                tierVal.innerText = resData.risk_level;
                tierVal.className = 'detail-val badge-flat';
                if (resData.risk_level === 'Low Risk') {
                    tierVal.style.color = 'var(--success-green)';
                } else if (resData.risk_level === 'Medium Risk') {
                    tierVal.style.color = 'var(--warning-orange)';
                } else {
                    tierVal.style.color = 'var(--danger-red)';
                }

                document.getElementById('result-model-name').innerText = resData.model;

                // Build reasons list dynamically
                buildRiskReasonsList(data, resData.prediction);
            } else {
                resultEmpty.innerHTML = `
                    <div class="empty-state text-danger">
                        <i class="fa-solid fa-triangle-exclamation"></i>
                        <h4>Evaluation Error</h4>
                        <p>${resData.message}</p>
                    </div>
                `;
                showNotification(resData.message, 'error');
            }
        })
        .catch(err => {
            console.error('Inference error:', err);
            resultEmpty.innerHTML = `
                <div class="empty-state text-danger">
                    <i class="fa-solid fa-triangle-exclamation"></i>
                    <h4>Network Communication Failure</h4>
                    <p>Failed to query Flask API endpoint.</p>
                </div>
            `;
        });
    });

    function buildRiskReasonsList(inputs, decision) {
        const list = document.getElementById('decision-reasons-list');
        list.innerHTML = ''; // reset

        const income = parseFloat(inputs.income);
        const yearsEmployed = parseFloat(inputs.years_employed);
        const age = parseFloat(inputs.age);
        const edu = inputs.education;

        const reasons = [];

        if (decision === 'Approved') {
            if (yearsEmployed >= 5) {
                reasons.push(`Stable employment: applicant holds ${yearsEmployed} years tenure (+).`);
            }
            if (income >= 150000) {
                reasons.push(`Strong annual income of $${income.toLocaleString()} offers reliable debt buffer (+).`);
            }
            if (edu === 'Higher education' || edu === 'Academic degree') {
                reasons.push(`Advanced education profile represents lower default risk tier (+).`);
            }
            if (inputs.own_realty === 'Y') {
                reasons.push(`Asset ownership: Real estate property is held (+).`);
            }
            if (reasons.length === 0) {
                reasons.push("Applicant features fall within established safety risk parameters.");
            }
        } else {
            // Rejection reasons
            if (yearsEmployed < 1.5) {
                reasons.push(`Short job duration: only ${yearsEmployed} years employed indicates lower occupational stability (-).`);
            }
            if (income < 80000) {
                reasons.push(`Annual income of $${income.toLocaleString()} is below threshold bounds (-).`);
            }
            if (age < 26) {
                reasons.push(`Age of ${age} falls into the younger statistical cohort with higher historical payment delay ratios (-).`);
            }
            if (edu === 'Lower secondary' || edu === 'Secondary / secondary special') {
                reasons.push(`Primary/secondary education cohort features higher delinquency coefficients historically (-).`);
            }
            if (parseInt(inputs.children) >= 2) {
                reasons.push(`High household size dependents (${inputs.children} children) increases financial leverage (-).`);
            }
            if (reasons.length === 0) {
                reasons.push("Accumulated minor risk factors exceeded acceptable margin bounds.");
            }
        }

        reasons.forEach(reason => {
            const li = document.createElement('li');
            li.innerText = reason;
            list.appendChild(li);
        });
    }

    // --- CUSTOMER ELIGIBILITY SELF SERVICE ---
    const customerForm = document.getElementById('customer-form');
    const customerResultEmpty = document.getElementById('customer-result-empty');
    const customerResultDisplay = document.getElementById('customer-result-display');

    customerForm.addEventListener('submit', (e) => {
        e.preventDefault();

        // Build data structure
        const data = {
            gender: 'F',
            family_status: 'Married',
            children: 0,
            fam_members: 2,
            housing: 'House / apartment',
            income_type: 'Working',
            occupation: 'Unknown',
            work_phone: 0,
            phone: 1,
            email: 1,
            income: parseFloat(document.getElementById('c-income').value),
            years_employed: parseFloat(document.getElementById('c-years_employed').value),
            education: document.getElementById('c-education').value,
            age: parseFloat(document.getElementById('c-age').value),
            own_realty: document.getElementById('c-own_realty').value,
            own_car: document.getElementById('c-own_car').value
        };

        customerResultEmpty.innerHTML = `
            <div class="empty-state">
                <i class="fa-solid fa-spinner fa-spin font-large text-glow"></i>
                <h4>Screening Profile</h4>
                <p>Generating your instant eligibility assessment...</p>
            </div>
        `;
        customerResultEmpty.classList.remove('hidden');
        customerResultDisplay.classList.add('hidden');

        fetch('/api/predict', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        })
        .then(res => res.json())
        .then(resData => {
            if (resData.status === 'success') {
                customerResultEmpty.classList.add('hidden');
                customerResultDisplay.classList.remove('hidden');

                const header = document.getElementById('c-result-header');
                const icon = document.getElementById('c-result-icon');
                const title = document.getElementById('c-result-title');
                const desc = document.getElementById('c-result-desc');
                
                const scoreVal = document.getElementById('c-score-val');
                scoreVal.innerText = resData.credit_score;

                const scorePercent = ((resData.credit_score - 300) / 550) * 100;
                const fillBar = document.getElementById('c-progress-fill');
                fillBar.style.width = `${scorePercent}%`;

                // Reset classes
                icon.className = 'fa-solid';
                scoreVal.className = 'customer-score-val';
                fillBar.className = 'progress-bar-fill';

                if (resData.prediction === 'Approved') {
                    icon.classList.add('fa-circle-check', 'approved');
                    title.innerText = 'Pre-Qualification Confirmed!';
                    desc.innerText = 'Excellent profile. You represent an optimal applicant rating.';
                    scoreVal.classList.add('approved');
                    fillBar.classList.add('approved');
                } else {
                    icon.classList.add('fa-circle-xmark', 'rejected');
                    title.innerText = 'Low Qualification Score';
                    desc.innerText = 'Based on credit records, you have higher risk attributes.';
                    scoreVal.classList.add('rejected');
                    fillBar.classList.add('rejected');
                }

                // Tips selection
                const tipsList = document.getElementById('customer-tips-list');
                tipsList.innerHTML = ''; // reset

                const tips = [
                    "Continuous Employment: Staying at your current employer for 2+ years increases scoring weight.",
                    "Asset Registration: Demonstrating ownership of real estate helps qualify you for higher limits."
                ];

                if (data.income < 100000) {
                    tips.push("Income Growth: Having a higher annual income or co-signer raises the card eligibility probability.");
                }
                if (data.age < 25) {
                    tips.push("Age Stability: Score parameters increase as credit file histories age and mature.");
                }

                tips.forEach(tip => {
                    const li = document.createElement('li');
                    li.innerText = tip;
                    tipsList.appendChild(li);
                });
            } else {
                customerResultEmpty.innerHTML = `
                    <div class="empty-state text-danger">
                        <i class="fa-solid fa-triangle-exclamation"></i>
                        <h4>Evaluation Error</h4>
                        <p>${resData.message}</p>
                    </div>
                `;
            }
        })
        .catch(err => {
            console.error('Self service predict error:', err);
            customerResultEmpty.innerHTML = `
                <div class="empty-state text-danger">
                    <i class="fa-solid fa-triangle-exclamation"></i>
                    <h4>API Communication Failure</h4>
                    <p>Failed to query Flask API endpoint.</p>
                </div>
            `;
        });
    });

    // --- COMPLIANCE BATCH SCREENING ---
    const runBatchBtn = document.getElementById('run-batch-btn');
    const batchTable = document.getElementById('batch-table');
    const batchBadge = document.getElementById('batch-count-badge');

    // Scenario 2 profiles: batch-screen applicants with past-due loan records and custom compliance cases
    const mockApplicants = [
        { name: 'Arthur Dent (Short Employment / Medium Income)', gender: 'M', age: 31, family_status: 'Married', children: 0, fam_members: 2, education: 'Secondary / secondary special', own_car: 'N', own_realty: 'Y', housing: 'House / apartment', income: 95000, income_type: 'Working', years_employed: 0.5, occupation: 'Drivers', work_phone: 0, phone: 0, email: 1 },
        { name: 'Tricia McMillan (High Income / High Tenure)', gender: 'F', age: 29, family_status: 'Single / not married', children: 0, fam_members: 1, education: 'Higher education', own_car: 'Y', own_realty: 'N', housing: 'Rented apartment', income: 190000, income_type: 'Commercial associate', years_employed: 6.0, occupation: 'Managers', work_phone: 1, phone: 1, email: 1 },
        { name: 'Ford Prefect (Low Income / High Dependents)', gender: 'M', age: 24, family_status: 'Civil marriage', children: 3, fam_members: 5, education: 'Lower secondary', own_car: 'N', own_realty: 'N', housing: 'With parents', income: 42000, income_type: 'Working', years_employed: 1.0, occupation: 'Laborers', work_phone: 0, phone: 0, email: 0 },
        { name: 'Zaphod Beeblebrox (Pensioner / Safe profile)', gender: 'M', age: 62, family_status: 'Married', children: 0, fam_members: 2, education: 'Higher education', own_car: 'Y', own_realty: 'Y', housing: 'House / apartment', income: 155000, income_type: 'Pensioner', years_employed: 0.0, occupation: 'Unknown', work_phone: 0, phone: 1, email: 0 },
        { name: 'Marvin Android (Unemployed / Past Due Risk)', gender: 'M', age: 45, family_status: 'Separated', children: 2, fam_members: 3, education: 'Secondary / secondary special', own_car: 'N', own_realty: 'N', housing: 'Municipal apartment', income: 38000, income_type: 'Working', years_employed: 0.2, occupation: 'Cleaning staff', work_phone: 0, phone: 0, email: 0 }
    ];

    runBatchBtn.addEventListener('click', () => {
        runBatchBtn.disabled = true;
        runBatchBtn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Processing Batch...';
        
        fetch('/api/batch-screen', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ applicants: mockApplicants })
        })
        .then(res => res.json())
        .then(data => {
            runBatchBtn.disabled = false;
            runBatchBtn.innerHTML = '<i class="fa-solid fa-circle-play"></i> Run Simulated Batch Screening';

            if (data.status === 'success') {
                const tbody = batchTable.querySelector('tbody');
                tbody.innerHTML = ''; // Clear previous row/empty state

                batchBadge.innerText = `${data.results.length} Completed`;
                batchBadge.style.backgroundColor = 'var(--success-green-glow)';
                batchBadge.style.color = 'var(--success-green)';

                data.results.forEach(app => {
                    const tr = document.createElement('tr');
                    
                    // Risk classification score format
                    let scoreClass = 'poor';
                    if (app.score >= 700) scoreClass = 'excellent';
                    else if (app.score >= 600) scoreClass = 'good';
                    else if (app.score >= 480) scoreClass = 'fair';

                    // Flags
                    let flagHtml = '<span>-</span>';
                    if (app.prediction === 'Rejected') {
                        flagHtml = `<span class="compliance-flag"><i class="fa-solid fa-triangle-exclamation"></i> HIGH DELINQUENCY RISK</span>`;
                    }

                    tr.innerHTML = `
                        <td><strong>${app.name}</strong></td>
                        <td>${app.age}</td>
                        <td>$${app.income.toLocaleString()}</td>
                        <td><span class="table-score ${scoreClass}">${app.score}</span></td>
                        <td><span class="table-badge ${app.prediction.toLowerCase()}">${app.prediction}</span></td>
                        <td>${flagHtml}</td>
                    `;
                    tbody.appendChild(tr);
                });
                showNotification('Batch screening completed. Flagged risky profiles listed.', 'success');
            } else {
                showNotification('Batch evaluation error: ' + data.message, 'error');
            }
        })
        .catch(err => {
            console.error('Batch error:', err);
            runBatchBtn.disabled = false;
            runBatchBtn.innerHTML = '<i class="fa-solid fa-circle-play"></i> Run Simulated Batch Screening';
            showNotification('Failed to execute batch prediction API.', 'error');
        });
    });

    // --- ALERTS SYSTEM ---
    function showNotification(message, type = 'info') {
        const container = document.getElementById('alert-container');
        container.classList.remove('hidden');

        const alert = document.createElement('div');
        alert.className = `alert ${type}`;
        
        let iconClass = 'fa-circle-info';
        if (type === 'success') iconClass = 'fa-circle-check';
        if (type === 'error') iconClass = 'fa-circle-xmark';
        if (type === 'warning') iconClass = 'fa-triangle-exclamation';

        alert.innerHTML = `
            <i class="fa-solid ${iconClass}"></i>
            <span>${message}</span>
        `;
        
        container.appendChild(alert);

        // Auto remove alert in 4 seconds
        setTimeout(() => {
            alert.style.animation = 'slideIn 0.3s ease-out reverse';
            setTimeout(() => {
                alert.remove();
                if (container.children.length === 0) {
                    container.classList.add('hidden');
                }
            }, 300);
        }, 4000);
    }

    // Initialize metrics query
    fetchModelMetrics();
});
