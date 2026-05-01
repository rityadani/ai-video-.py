function simulateGeneration() {
    const btnText = document.getElementById('btnText');
    const prompt = document.getElementById('promptInput').value;
    const preview = document.querySelector('.video-preview-placeholder');

    if (!prompt) {
        alert("Please enter a scene prompt first!");
        return;
    }

    // Update UI to loading state
    btnText.innerHTML = "Processing Neural Nodes...";
    document.querySelector('.btn-generate').style.opacity = "0.7";
    document.querySelector('.btn-generate').disabled = true;

    // Simulate AI thinking and generating
    preview.innerHTML = `
        <div class="neural-spinner"></div>
        <p>Synthesizing visual patterns...</p>
        <div class="mini-progress-container">
            <div class="mini-progress"></div>
        </div>
    `;

    setTimeout(() => {
        btnText.innerHTML = "Compiling Assets...";
        
        setTimeout(() => {
            btnText.innerHTML = "Execute Neural Generation";
            document.querySelector('.btn-generate').style.opacity = "1";
            document.querySelector('.btn-generate').disabled = false;
            
            // Show result
            preview.innerHTML = `
                <div class="success-preview">
                    <i class="fas fa-check-circle" style="color: #4ade80; font-size: 4rem;"></i>
                    <p style="color: white; font-weight: 600;">Generation Complete!</p>
                    <button class="btn-play-small"><i class="fas fa-play"></i> Play Preview</button>
                </div>
            `;
            
            // Add a fun notification
            showNotification("AI Video Generated Successfully!");
        }, 2000);
    }, 3000);
}

function showNotification(msg) {
    const toast = document.createElement('div');
    toast.className = 'ai-toast';
    toast.innerHTML = `<i class="fas fa-robot"></i> ${msg}`;
    document.body.appendChild(toast);
    
    setTimeout(() => {
        toast.classList.add('show');
        setTimeout(() => {
            toast.classList.remove('show');
            setTimeout(() => toast.remove(), 500);
        }, 3000);
    }, 100);
}

// Add some dynamic styles for the simulation
const style = document.createElement('style');
style.innerHTML = `
    .neural-spinner {
        width: 50px;
        height: 50px;
        border: 3px solid rgba(99, 102, 241, 0.2);
        border-top: 3px solid #6366f1;
        border-radius: 50%;
        animation: spin 1s linear infinite;
    }
    @keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
    
    .mini-progress-container {
        width: 150px;
        height: 4px;
        background: rgba(255,255,255,0.1);
        border-radius: 2px;
        overflow: hidden;
    }
    .mini-progress {
        width: 100%;
        height: 100%;
        background: #6366f1;
        animation: load 5s linear;
    }
    @keyframes load { 0% { width: 0; } 100% { width: 100%; } }
    
    .ai-toast {
        position: fixed;
        bottom: -50px;
        right: 30px;
        background: #6366f1;
        color: white;
        padding: 15px 25px;
        border-radius: 12px;
        display: flex;
        align-items: center;
        gap: 12px;
        font-weight: 600;
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        transition: 0.5s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        z-index: 9999;
    }
    .ai-toast.show { bottom: 30px; }
    
    .btn-play-small {
        margin-top: 15px;
        background: rgba(255,255,255,0.1);
        border: 1px solid rgba(255,255,255,0.2);
        color: white;
        padding: 8px 16px;
        border-radius: 8px;
        cursor: pointer;
    }
    .success-preview {
        display: flex;
        flex-direction: column;
        align-items: center;
    }
`;
document.head.appendChild(style);
