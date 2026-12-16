import './media.js'

document.querySelectorAll('.hook').forEach(hook => {
  const button = document.createElement('button')
  button.className = 'copy-hook'
  button.type = 'button'
  button.textContent = 'Copiar idea ↗'
  button.setAttribute('aria-label', `Copiar ${hook.querySelector('.cat').textContent}`)
  const status = document.createElement('span')
  status.className = 'copy-status'
  status.setAttribute('role', 'status')
  button.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(hook.querySelector('.ex').textContent.trim())
      status.textContent = '¡Copiado!'
    } catch { status.textContent = 'Selecciona el texto para copiarlo.' }
    setTimeout(() => { status.textContent = '' }, 2500)
  })
  hook.append(button, status)
})
const links = [...document.querySelectorAll('.nav-links a')]
const observer = new IntersectionObserver(entries => {
  entries.forEach(entry => {
    if (!entry.isIntersecting) return
    links.forEach(link => {
      if (link.hash === `#${entry.target.id}`) link.setAttribute('aria-current', 'location')
      else link.removeAttribute('aria-current')
    })
  })
}, { rootMargin: '-15% 0px -55% 0px' })
links.forEach(link => observer.observe(document.querySelector(link.hash)))
