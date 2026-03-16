const API_URL = '/api';

async function loadPosts() {
    const container = document.getElementById('posts-container');
    
    try {
        const response = await fetch(`${API_URL}/posts`);
        const posts = await response.json();
        
        if (posts.length === 0) {
            container.innerHTML = '<p class="loading">Nenhum post encontrado.</p>';
            return;
        }
        
        container.innerHTML = posts.map(post => `
            <div class="post-card" onclick="window.location.href='/post.html?id=${post.id}'">
                <h3>${escapeHtml(post.title)}</h3>
                <div class="post-meta">
                    Por ${escapeHtml(post.author)} • ${formatDate(post.created_at)}
                </div>
                <p class="post-excerpt">${escapeHtml(truncate(post.content, 150))}</p>
            </div>
        `).join('');
    } catch (error) {
        container.innerHTML = '<div class="error">Erro ao carregar posts. Tente novamente.</div>';
        console.error('Error loading posts:', error);
    }
}

async function loadPost() {
    const urlParams = new URLSearchParams(window.location.search);
    const postId = urlParams.get('id');
    const container = document.getElementById('post-content');
    
    if (!postId) {
        container.innerHTML = '<div class="error">Post não encontrado.</div>';
        return;
    }
    
    try {
        const response = await fetch(`${API_URL}/posts/${postId}`);
        
        if (!response.ok) {
            throw new Error('Post not found');
        }
        
        const post = await response.json();
        
        container.innerHTML = `
            <h1>${escapeHtml(post.title)}</h1>
            <div class="post-meta">
                Por ${escapeHtml(post.author)} • ${formatDate(post.created_at)}
                ${post.updated_at !== post.created_at ? ` • Atualizado em ${formatDate(post.updated_at)}` : ''}
            </div>
            <div class="post-content">${escapeHtml(post.content).replace(/\n/g, '<br>')}</div>
        `;
    } catch (error) {
        container.innerHTML = '<div class="error">Post não encontrado.</div>';
        console.error('Error loading post:', error);
    }
}

async function createPost(event) {
    event.preventDefault();
    
    const form = event.target;
    const submitBtn = form.querySelector('button[type="submit"]');
    const originalText = submitBtn.textContent;
    
    submitBtn.disabled = true;
    submitBtn.textContent = 'Publicando...';
    
    const postData = {
        title: form.title.value,
        author: form.author.value,
        content: form.content.value
    };
    
    try {
        const response = await fetch(`${API_URL}/posts`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(postData)
        });
        
        if (!response.ok) {
            throw new Error('Failed to create post');
        }
        
        const result = await response.json();
        window.location.href = `/post.html?id=${result.id}`;
    } catch (error) {
        alert('Erro ao criar post. Tente novamente.');
        console.error('Error creating post:', error);
        submitBtn.disabled = false;
        submitBtn.textContent = originalText;
    }
}

async function deletePost() {
    const urlParams = new URLSearchParams(window.location.search);
    const postId = urlParams.get('id');
    
    if (!postId) return;
    
    if (!confirm('Tem certeza que deseja deletar este post?')) {
        return;
    }
    
    try {
        const response = await fetch(`${API_URL}/posts/${postId}`, {
            method: 'DELETE'
        });
        
        if (!response.ok) {
            throw new Error('Failed to delete post');
        }
        
        window.location.href = '/';
    } catch (error) {
        alert('Erro ao deletar post. Tente novamente.');
        console.error('Error deleting post:', error);
    }
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

function truncate(text, length) {
    if (text.length <= length) return text;
    return text.substring(0, length) + '...';
}

function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('pt-BR', {
        year: 'numeric',
        month: 'long',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });
}
