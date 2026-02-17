const API_URL = 'http://localhost:8000';
let token = null;

async function login() {
    const email = document.getElementById('email').value;
    const password = document.getElementById('password').value;
    
    const response = await fetch(`${API_URL}/auth/token`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        body: `username=${encodeURIComponent(email)}&password=${encodeURIComponent(password)}`
    });
    
    if (response.ok) {
        const data = await response.json();
        token = data.access_token;
        document.getElementById('auth').style.display = 'none';
        document.getElementById('main').style.display = 'block';
        getUserInfo();
    } else {
        alert('Login failed');
    }
}

async function getUserInfo() {
    const response = await fetch(`${API_URL}/users/me`, {
        headers: { 'Authorization': `Bearer ${token}` }
    });
    const user = await response.json();
    document.getElementById('user-name').textContent = user.full_name || user.email;
}

async function logMood() {
    const moodScore = document.getElementById('mood-score').value;
    const moodDesc = document.getElementById('mood-desc').value;
    
    const response = await fetch(`${API_URL}/mood/`, {
        method: 'POST',
        headers: {
            'Authorization': `Bearer ${token}`,
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ mood_score: parseFloat(moodScore), description: moodDesc })
    });
    
    if (response.ok) {
        alert('Mood logged');
    }
}

async function sendMessage() {
    const message = document.getElementById('chat-message').value;
    
    const response = await fetch(`${API_URL}/chat/`, {
        method: 'POST',
        headers: {
            'Authorization': `Bearer ${token}`,
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ message })
    });
    
    if (response.ok) {
        const chat = await response.json();
        const chatHistory = document.getElementById('chat-history');
        chatHistory.innerHTML += `<p><b>You:</b> ${chat.message}<br><b>AI:</b> ${chat.response}</p>`;
        document.getElementById('chat-message').value = '';
    }
}

async function loadExercises() {
    const response = await fetch(`${API_URL}/exercises/`, {
        headers: { 'Authorization': `Bearer ${token}` }
    });
    const exercises = await response.json();
    const exercisesDiv = document.getElementById('exercises');
    exercises.forEach(ex => {
        exercisesDiv.innerHTML += `<p><b>${ex.name}</b>: ${ex.description}</p>`;
    });
}

function showRegister() {
    alert('Registration not implemented in this frontend. Use /auth/register endpoint.');
}

function logout() {
    token = null;
    document.getElementById('auth').style.display = 'block';
    document.getElementById('main').style.display = 'none';
}

document.getElementById('login-form').addEventListener('submit', (e) => {
    e.preventDefault();
    login();
});

if (token) {
    loadExercises();
}