// API Configuration
const API_BASE_URL = 'http://localhost:5000/api';

// Utility functions
function showMessage(message, type = 'info') {
    const messageDiv = document.getElementById('message');
    if (messageDiv) {
        messageDiv.textContent = message;
        messageDiv.className = `message ${type}`;
        messageDiv.style.display = 'block';
        
        // Auto-hide after 5 seconds
        setTimeout(() => {
            messageDiv.style.display = 'none';
        }, 5000);
    }
}

function getAuthToken() {
    return localStorage.getItem('authToken');
}

function setAuthToken(token) {
    localStorage.setItem('authToken', token);
}

function removeAuthToken() {
    localStorage.removeItem('authToken');
}

function isAuthenticated() {
    return !!getAuthToken();
}

function redirectToLogin() {
    window.location.href = 'login.html';
}

// API helper function with JWT
async function apiCall(endpoint, options = {}) {
    const token = getAuthToken();
    const url = `${API_BASE_URL}${endpoint}`;
    
    const defaultOptions = {
        headers: {
            'Content-Type': 'application/json',
        },
    };
    
    if (token) {
        defaultOptions.headers['Authorization'] = `Bearer ${token}`;
    }
    
    const finalOptions = {
        ...defaultOptions,
        ...options,
        headers: {
            ...defaultOptions.headers,
            ...options.headers,
        },
    };
    
    try {
        const response = await fetch(url, finalOptions);
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.error || 'Request failed');
        }
        
        return data;
    } catch (error) {
        console.error('API call failed:', error);
        throw error;
    }
}

// Authentication functions
async function signup(username, email, password) {
    try {
        const response = await apiCall('/auth/signup', {
            method: 'POST',
            body: JSON.stringify({ username, email, password }),
        });
        
        showMessage('Account created successfully! Please login.', 'success');
        setTimeout(() => {
            window.location.href = 'login.html';
        }, 2000);
        
        return response;
    } catch (error) {
        showMessage(error.message, 'error');
        throw error;
    }
}

async function login(username, password) {
    try {
        const response = await apiCall('/auth/login', {
            method: 'POST',
            body: JSON.stringify({ username, password }),
        });
        
        setAuthToken(response.access_token);
        showMessage('Login successful!', 'success');
        
        setTimeout(() => {
            window.location.href = 'chat.html';
        }, 1000);
        
        return response;
    } catch (error) {
        showMessage(error.message, 'error');
        throw error;
    }
}

function logout() {
    removeAuthToken();
    showMessage('Logged out successfully!', 'success');
    setTimeout(() => {
        window.location.href = 'index.html';
    }, 1000);
}

// Chat functions
async function sendMessage(prompt) {
    try {
        const response = await apiCall('/ai/chat', {
            method: 'POST',
            body: JSON.stringify({ prompt }),
        });
        
        return response.response;
    } catch (error) {
        if (error.message.includes('401') || error.message.includes('Unauthorized')) {
            showMessage('Please login to continue chatting.', 'error');
            setTimeout(() => {
                redirectToLogin();
            }, 2000);
        } else {
            showMessage('Failed to send message. Please try again.', 'error');
        }
        throw error;
    }
}

function addMessageToChat(content, isUser = false) {
    const chatMessages = document.getElementById('chatMessages');
    if (!chatMessages) return;
    
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${isUser ? 'user-message' : 'ai-message'}`;
    
    const messageContent = document.createElement('div');
    messageContent.className = 'message-content';
    
    if (isUser) {
        messageContent.innerHTML = `<strong>You:</strong> ${content}`;
    } else {
        messageContent.innerHTML = `<strong>Study Buddy AI:</strong> ${content}`;
    }
    
    messageDiv.appendChild(messageContent);
    chatMessages.appendChild(messageDiv);
    
    // Scroll to bottom
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Payment functions
async function initiatePayment(amount, currency) {
    try {
        const response = await apiCall('/payments/pay', {
            method: 'POST',
            body: JSON.stringify({ amount, currency }),
        });
        
        showMessage('Redirecting to payment...', 'info');
        
        // Open payment link in new tab
        window.open(response.checkout_url, '_blank');
        
        return response;
    } catch (error) {
        if (error.message.includes('401') || error.message.includes('Unauthorized')) {
            showMessage('Please login to make a payment.', 'error');
            setTimeout(() => {
                redirectToLogin();
            }, 2000);
        } else {
            showMessage('Failed to initiate payment. Please try again.', 'error');
        }
        throw error;
    }
}

// Form handlers
function handleSignupForm(event) {
    event.preventDefault();
    
    const formData = new FormData(event.target);
    const username = formData.get('username');
    const email = formData.get('email');
    const password = formData.get('password');
    const confirmPassword = formData.get('confirmPassword');
    
    // Validation
    if (password !== confirmPassword) {
        showMessage('Passwords do not match.', 'error');
        return;
    }
    
    if (password.length < 6) {
        showMessage('Password must be at least 6 characters long.', 'error');
        return;
    }
    
    if (username.length < 3) {
        showMessage('Username must be at least 3 characters long.', 'error');
        return;
    }
    
    signup(username, email, password);
}

function handleLoginForm(event) {
    event.preventDefault();
    
    const formData = new FormData(event.target);
    const username = formData.get('username');
    const password = formData.get('password');
    
    login(username, password);
}

function handleChatForm(event) {
    event.preventDefault();
    
    const messageInput = document.getElementById('messageInput');
    const prompt = messageInput.value.trim();
    
    if (!prompt) {
        showMessage('Please enter a message.', 'error');
        return;
    }
    
    // Add user message to chat
    addMessageToChat(prompt, true);
    
    // Clear input
    messageInput.value = '';
    
    // Show loading message
    const loadingMessage = document.createElement('div');
    loadingMessage.className = 'message ai-message';
    loadingMessage.innerHTML = '<div class="message-content"><strong>Study Buddy AI:</strong> Thinking...</div>';
    document.getElementById('chatMessages').appendChild(loadingMessage);
    
    // Send message to AI
    sendMessage(prompt)
        .then(response => {
            // Remove loading message
            const messages = document.getElementById('chatMessages');
            messages.removeChild(loadingMessage);
            
            // Add AI response
            addMessageToChat(response, false);
        })
        .catch(error => {
            // Remove loading message
            const messages = document.getElementById('chatMessages');
            if (loadingMessage.parentNode) {
                messages.removeChild(loadingMessage);
            }
            
            // Add error message
            addMessageToChat('Sorry, I encountered an error. Please try again.', false);
        });
}

// Page initialization
function initializePage() {
    const currentPage = window.location.pathname.split('/').pop();
    
    // Check authentication for protected pages
    if (['chat.html', 'payments.html'].includes(currentPage)) {
        if (!isAuthenticated()) {
            showMessage('Please login to access this page.', 'error');
            setTimeout(() => {
                redirectToLogin();
            }, 2000);
            return;
        }
        
        // Show user info if available
        const userInfo = document.getElementById('userInfo');
        if (userInfo) {
            // In a real app, you'd get this from the JWT token or API call
            userInfo.textContent = 'Welcome back!';
        }
    }
    
    // Initialize forms
    const signupForm = document.getElementById('signupForm');
    if (signupForm) {
        signupForm.addEventListener('submit', handleSignupForm);
    }
    
    const loginForm = document.getElementById('loginForm');
    if (loginForm) {
        loginForm.addEventListener('submit', handleLoginForm);
    }
    
    const chatForm = document.getElementById('chatForm');
    if (chatForm) {
        chatForm.addEventListener('submit', handleChatForm);
    }
    
    // Initialize logout button
    const logoutBtn = document.getElementById('logoutBtn');
    if (logoutBtn) {
        logoutBtn.addEventListener('click', logout);
    }
    
    // Auto-focus message input on chat page
    const messageInput = document.getElementById('messageInput');
    if (messageInput) {
        messageInput.focus();
    }
}

// Global functions for HTML onclick handlers
window.initiatePayment = initiatePayment;

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', initializePage);
