const runBtn = document.getElementById('run-btn');
const scriptInput = document.getElementById('script');
const langSelect = document.getElementById('language');
const toneSelect = document.getElementById('tone');
const resultsPanel = document.getElementById('results-panel');
const progressBar = document.getElementById('progress-bar');
const statusText = document.getElementById('status-text');
const transPreview = document.getElementById('translation-preview');
const scoreVal = document.getElementById('score-val');
const finalStatus = document.getElementById('final-status');

const nodes = {
    translator: document.getElementById('node-translator'),
    voice_generator: document.getElementById('node-voice'),
    sync: document.getElementById('node-sync'),
    subtitle: document.getElementById('node-subtitle'),
    compliance: document.getElementById('node-compliance')
};

runBtn.addEventListener('click', async () => {
    const script = scriptInput.value.trim();
    if (!script) {
        alert("Please enter a script.");
        return;
    }

    // Reset UI
    resultsPanel.classList.remove('hidden');
    progressBar.style.width = '5%';
    statusText.innerText = "Initializing swarm...";
    transPreview.innerText = "Processing...";
    Object.values(nodes).forEach(n => n.classList.remove('active'));
    
    try {
        const response = await fetch('/api/run', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                script,
                target_language: langSelect.value,
                tone: toneSelect.value
            })
        });

        const data = await response.json();
        pollJobStatus(data.job_id);
    } catch (err) {
        statusText.innerText = "Error initializing swarm.";
        console.error(err);
    }
});

async function pollJobStatus(jobId) {
    const interval = setInterval(async () => {
        try {
            const res = await fetch(`/api/job/${jobId}`);
            const job = await res.json();

            // Update Progress
            const completedAgents = job.progress || [];
            updateNodes(completedAgents);
            
            if (job.status === 'running') {
                const progressPercent = Math.min(10 + (completedAgents.length * 18), 90);
                progressBar.style.width = `${progressPercent}%`;
                statusText.innerText = `Swarm in progress: ${completedAgents.length + 1}/5 agents working...`;
            }

            if (job.status === 'completed') {
                clearInterval(interval);
                progressBar.style.width = '100%';
                statusText.innerText = "Swarm mission complete.";
                transPreview.innerText = job.result.translated_script;
                scoreVal.innerText = job.result.compliance_score;
                finalStatus.innerText = "Success";
                updateNodes(completedAgents, true);
            }

            if (job.status === 'failed') {
                clearInterval(interval);
                statusText.innerText = `Failed: ${job.error}`;
                finalStatus.innerText = "Failed";
            }
        } catch (err) {
            console.error("Polling error:", err);
        }
    }, 1000);
}

function updateNodes(history, finished = false) {
    const agentSequence = ['translator', 'voice_generator', 'sync', 'subtitle', 'compliance'];
    const completedCount = history.length;

    agentSequence.forEach((agent, index) => {
        if (index < completedCount || (finished && index === completedCount - 1)) {
            nodes[agent].classList.add('active');
        }
    });
}
