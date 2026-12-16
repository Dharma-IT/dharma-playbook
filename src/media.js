export function describeMedia(source, base = 'https://localhost/') {
  let url
  try { url = new URL(source, base) } catch { return { type: 'invalid' } }
  if (!['https:', 'http:'].includes(url.protocol)) return { type: 'invalid' }
  const host = url.hostname.toLowerCase()
  const tiktok = host === 'tiktok.com' || host.endsWith('.tiktok.com')
  if (!tiktok) return { type: 'video', url: url.href }
  const id = url.pathname.match(/^\/@[^/]+\/video\/(\d+)\/?$/)?.[1]
    || url.pathname.match(/^\/player\/v1\/(\d+)\/?$/)?.[1]
  return id
    ? { type: 'tiktok', url: url.href, embed: `https://www.tiktok.com/player/v1/${id}?controls=1&autoplay=0&loop=1` }
    : { type: 'tiktok-link', url: url.href }
}

export function hydrateMedia(card) {
  if (card.dataset.loaded) return
  const media = describeMedia(card.dataset.src, document.baseURI)
  card.dataset.loaded = 'true'
  card.style.background = ''
  card.replaceChildren()
  const status = document.createElement('p')
  status.className = 'media-status'
  status.setAttribute('role', 'status')
  if (media.type === 'tiktok') {
    card.classList.add('tiktok-item')
    const frame = document.createElement('iframe')
    const embedUrl = new URL(media.embed)
    if (card.matches('.shot-media')) {
      embedUrl.searchParams.set('autoplay', '1')
      embedUrl.searchParams.set('force_muted', '1')
    }
    frame.src = embedUrl.href
    frame.title = 'Video de referencia de TikTok'
    frame.loading = 'lazy'
    frame.allow = 'autoplay; fullscreen; encrypted-media; picture-in-picture'
    frame.allowFullscreen = true
    card.append(frame)
  } else if (media.type === 'video') {
    const video = document.createElement('video')
    video.src = media.url
    if (card.dataset.poster) video.poster = card.dataset.poster
    video.controls = true
    video.loop = true
    video.playsInline = true
    video.preload = 'none'
    video.addEventListener('error', () => { status.textContent = 'No se pudo cargar el video. Abre el enlace original.' })
    card.append(video)
  } else {
    status.textContent = media.type === 'tiktok-link'
      ? 'Para reproducir aquí, usa el enlace completo de TikTok: tiktok.com/@usuario/video/123…'
      : 'El enlace del video no es válido.'
  }
  card.append(status)
  if (media.url) {
    const link = document.createElement('a')
    link.className = 'media-original'
    link.href = media.url
    link.target = '_blank'
    link.rel = 'noopener noreferrer'
    link.textContent = media.type.startsWith('tiktok') ? 'Ver en TikTok ↗' : 'Abrir video ↗'
    card.append(link)
  }
}

document.querySelectorAll('.shot-media[data-src]').forEach(hydrateMedia)

document.querySelectorAll('.benefits-toggle, .hooks-toggle').forEach(button => {
  button.addEventListener('click', () => {
    if (button.getAttribute('aria-expanded') !== 'true') return
    document.getElementById(button.getAttribute('aria-controls'))
      ?.querySelectorAll('.vidlib-item[data-src]').forEach(hydrateMedia)
  })
})
