# Dharma Creator Playbook

## Changing library videos

In `index.html`, change a `.vidlib-item` element's `data-src` to either:

- A full public TikTok URL: `https://www.tiktok.com/@creator/video/6718335390845095173`
- A direct MP4 URL or local path: `/uploads/my-video.mp4` (file in `public/uploads/`).

Players load when the video library opens. TikTok links use the official embedded player. Short links such as `vm.tiktok.com` must first be opened in a browser and replaced with the full video URL. Every player includes a link to the original video. TikTok availability depends on the original post remaining accessible.

For MP4s, set `data-poster` and the card's `background-image` to your thumbnail. TikTok players do not need a poster once loaded. The animated examples elsewhere in the guide remain GIF images; this URL support applies to video library cards.

## Development template

This template provides a minimal setup to get React working in Vite with HMR and some ESLint rules.

Currently, two official plugins are available:

- [@vitejs/plugin-react](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react) uses [Oxc](https://oxc.rs)
- [@vitejs/plugin-react-swc](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react-swc) uses [SWC](https://swc.rs/)

## React Compiler

The React Compiler is not enabled on this template because of its impact on dev & build performances. To add it, see [this documentation](https://react.dev/learn/react-compiler/installation).

## Expanding the ESLint configuration

If you are developing a production application, we recommend using TypeScript with type-aware lint rules enabled. Check out the [TS template](https://github.com/vitejs/vite/tree/main/packages/create-vite/template-react-ts) for information on how to integrate TypeScript and [`typescript-eslint`](https://typescript-eslint.io) in your project.
