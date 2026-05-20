document.addEventListener('DOMContentLoaded', () => {
    // Theme Toggling
    const themeToggleBtn = document.getElementById('theme-toggle');
    const themeToggleMobileBtn = document.getElementById('theme-toggle-mobile');
    const themeIcon = document.getElementById('theme-icon');
    const themeIconMobile = document.getElementById('theme-icon-mobile');
    const htmlElement = document.documentElement;

    function applyTheme(theme) {
        if (theme === 'light') {
            htmlElement.classList.remove('dark');
            if (themeIcon) { themeIcon.classList.remove('fa-moon'); themeIcon.classList.add('fa-sun'); }
            if (themeIconMobile) { themeIconMobile.classList.remove('fa-moon'); themeIconMobile.classList.add('fa-sun'); }
        } else {
            htmlElement.classList.add('dark');
            if (themeIcon) { themeIcon.classList.remove('fa-sun'); themeIcon.classList.add('fa-moon'); }
            if (themeIconMobile) { themeIconMobile.classList.remove('fa-sun'); themeIconMobile.classList.add('fa-moon'); }
        }
    }

    // Check saved theme
    const savedTheme = localStorage.getItem('theme') || (window.matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark');
    applyTheme(savedTheme);

    const handleThemeToggle = () => {
        const isDark = htmlElement.classList.contains('dark');
        const newTheme = isDark ? 'light' : 'dark';
        localStorage.setItem('theme', newTheme);
        applyTheme(newTheme);
    };

    if (themeToggleBtn) themeToggleBtn.addEventListener('click', handleThemeToggle);
    if (themeToggleMobileBtn) themeToggleMobileBtn.addEventListener('click', handleThemeToggle);

    // Mobile Menu Toggle
    const mobileMenuToggle = document.getElementById('mobile-menu-toggle');
    const mobileMenu = document.getElementById('mobile-menu');
    if (mobileMenuToggle && mobileMenu) {
        mobileMenuToggle.addEventListener('click', () => {
            mobileMenu.classList.toggle('hidden');
        });
    }

    // Chatbot Logic
    const chatbotToggle = document.getElementById('chatbot-toggle');
    const chatbotWindow = document.getElementById('chatbot-window');
    const chatbotClose = document.getElementById('chatbot-close');
    const chatForm = document.getElementById('chat-form');
    const chatInput = document.getElementById('chat-input');
    const chatMessages = document.getElementById('chat-messages');

    if(chatbotToggle && chatbotWindow) {
        chatbotToggle.addEventListener('click', () => {
            chatbotWindow.classList.toggle('hidden');
            chatbotWindow.classList.toggle('flex');
            if(!chatbotWindow.classList.contains('hidden')) {
                chatInput.focus();
            }
        });

        chatbotClose.addEventListener('click', () => {
            chatbotWindow.classList.add('hidden');
            chatbotWindow.classList.remove('flex');
        });

        chatForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const message = chatInput.value.trim();
            if (!message) return;

            // Add user message
            addChatMessage(message, 'user');
            chatInput.value = '';

            // Loading indicator
            const loadingId = addChatMessage('...', 'bot', true);

            // Fetch response from server
            try {
                const response = await fetch('/api/chat', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ message })
                });
                const data = await response.json();
                
                // Remove loading and add actual response
                document.getElementById(loadingId).remove();
                addChatMessage(data.reply, 'bot');
            } catch (error) {
                document.getElementById(loadingId).remove();
                addChatMessage('Sorry, I encountered an error. Please try again later.', 'bot');
            }
        });
    }

    function addChatMessage(text, sender, isLoading = false) {
        const id = 'msg-' + Date.now();
        const div = document.createElement('div');
        div.id = id;
        div.className = 'flex gap-2 ' + (sender === 'user' ? 'flex-row-reverse' : '');
        
        let icon = sender === 'user' ? '<i class="fa-solid fa-user text-xs"></i>' : '<i class="fa-solid fa-robot text-xs"></i>';
        let iconColor = sender === 'user' ? 'bg-secondary' : 'bg-primary';
        let bubbleClass = sender === 'user' ? 
            'bg-gradient-to-r from-primary to-secondary text-white rounded-tr-none' : 
            'bg-gray-100 dark:bg-gray-700 rounded-tl-none';
            
        div.innerHTML = `
            <div class="w-8 h-8 rounded-full ${iconColor} flex items-center justify-center text-white flex-shrink-0">
                ${icon}
            </div>
            <div class="${bubbleClass} p-3 rounded-2xl text-sm max-w-[80%] ${isLoading ? 'animate-pulse' : ''}">
                ${text}
            </div>
        `;
        chatMessages.appendChild(div);
        chatMessages.scrollTop = chatMessages.scrollHeight;
        return id;
    }
});
