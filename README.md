# Wedding invitation — Vercel production

The website is the static `public/` folder. No framework, install step or build command is needed.

Preview from the project directory:

```sh
python3 -m http.server 8080 --directory public
```

Deploy from this project directory using Vercel CLI:

```sh
npx vercel --prod
```

Select the intended Vercel account/project when prompted. The checked-in `vercel.json` selects **Other** as the framework, no build/install command, and **public** as the output directory. For an existing project, verify its Root Directory is this project root. This preparation does not publish automatically.

`.vercelignore` allows only `public/` and the Vercel configuration into a CLI upload. Do not upload `originals/`, `reference/`, `work/`, the whole Git repository, or personal source photos. Do not add a Git remote or push this private archive to deploy it.

Images keep their existing filenames and are cached for one hour, with background revalidation. If an image is replaced later, allow the cache to refresh or use a fresh deployment URL when reviewing it.

The ceremony is **Friday · 1 January 2027 · 1:35 pm** in IST. `CONFIG.countdownTimestamp` holds the fixed-offset countdown target. Sound defaults to enabled for new visitors and plays when they tap/click/keyboard-open the envelope; saved mute choices persist. Browsers require an interaction before audible playback.

Before sharing, check the opening, section navigation, image gallery, directions, calendar import and lantern hold on a real phone. Once the final production URL is known, record it in `DETAILS.md` and add absolute `og:url` / `og:image` tags before re-deploying for WhatsApp previews. No URL is invented in the current files.

References: [Vercel static configuration](https://vercel.com/docs/project-configuration/vercel-json), [Vercel upload exclusions](https://vercel.com/docs/deployments/vercel-ignore), [Web Audio interaction requirement](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API/Best_practices).
