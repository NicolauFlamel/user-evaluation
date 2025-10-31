const form = document.getElementById('vagaForm');
const submitButton = form.querySelector('button[type="submit"]');
const resultsContainer = document.getElementById('resultado');
const statusText = document.getElementById('status');
const profileTemplate = document.getElementById('perfil-template');

const STATUS_CLASSES = ['status--loading', 'status--success', 'status--error'];

const setStatus = (message, variant = 'info') => {
  STATUS_CLASSES.forEach(cls => statusText.classList.remove(cls));
  if (variant === 'loading') statusText.classList.add('status--loading');
  if (variant === 'success') statusText.classList.add('status--success');
  if (variant === 'error') statusText.classList.add('status--error');
  statusText.textContent = message;
};

const buildPayload = () => {
  const data = new FormData(form);
  return Object.fromEntries(
    Array.from(data.entries()).map(([key, value]) => [key, value.trim()])
  );
};

const clearResults = () => {
  resultsContainer.innerHTML = '';
};

const renderProfiles = profiles => {
  clearResults();
  profiles.forEach(profile => {
    const node = profileTemplate.content.cloneNode(true);
    node.querySelector('.profile-name').textContent = profile.name ?? 'Profissional';
    node.querySelector('.profile-score').textContent = `${Math.round(profile.score ?? 0)}%`;
    node.querySelector('.profile-reason').textContent = profile.reason ?? '';
    const link = node.querySelector('.profile-link');
    if (profile.linkedin) {
      link.href = profile.linkedin;
    } else {
      link.removeAttribute('href');
      link.textContent = 'Perfil indisponível';
      link.classList.add('profile-link--disabled');
    }
    resultsContainer.appendChild(node);
  });
};

const handleError = error => {
  console.error('[frontend] analyze error', error);
  setStatus('Não foi possível analisar a vaga. Tente novamente em instantes.', 'error');
};

const analyzeVaga = async payload => {
  setStatus('Analisando vaga...', 'loading');
  submitButton.disabled = true;

  try {
    const response = await fetch('http://localhost:8000/analyze', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify(payload)
    });

    if (!response.ok) {
      throw new Error(`Request failed: ${response.status}`);
    }

    const profiles = await response.json();

    if (!profiles || profiles.length === 0) {
      clearResults();
      setStatus('Nenhum profissional compatível encontrado.', 'success');
      return;
    }

    renderProfiles(profiles);
    setStatus(`Encontramos ${profiles.length} profissional(is) compatíveis.`, 'success');
  } catch (error) {
    handleError(error);
  } finally {
    submitButton.disabled = false;
  }
};

form.addEventListener('submit', event => {
  event.preventDefault();
  const payload = buildPayload();
  analyzeVaga(payload);
});

form.addEventListener('reset', () => {
  clearResults();
  setStatus('Preencha o formulário para iniciar a análise.');
});
