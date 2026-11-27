# KorisLab deployment and current-season data

Production URL: https://korislab.vercel.app. The existing Vercel project is `petudesigns-projects/korislab`, linked to the GitHub main branch. Its Root Directory is `prototypes/paper-home`. The original `web` app was removed in November 2026; it remains in git history.

The new app pins pnpm 11.25.0 and installs with a frozen lockfile. Node 24 builds both the static assets and `.vercel/output` renderer. No blanket SPA rewrite is needed: the generated renderer returns real HTTP 404 and scoped SEO HTML. The initial renderer has no visible skeleton or text-summary flash when JavaScript is enabled.

`.github/workflows/update-season.yml` publishes verified season indexes under `data/published` and writes per-match shot charts and replays straight into `public/data/matches/{women,men}/`. It then runs `python prototypes/paper-home/scripts/sync-data.py`, which copies the current-season aggregates and player shot/assist/profile files into the app and records the match files in the manifest. Historical sources remain intact. The workflow builds the new UI and runs its tests before committing refreshed snapshots. A successful commit triggers the new Vercel production build.

The sync script makes no network requests; it uses already-published, validated ingestion output and preserves its actual update timestamp. It is idempotent. Source failures or frontend test failures prevent the data commit. Missing files retain the last available verified copy rather than inventing data.

The temporary Ignored Build Step used during the first manual release must be removed after this migration (`commandForIgnoringBuildStep: null`). Otherwise legacy bot commits without the new app were intentionally skipped. A rollback can use the retained previous Vercel deployment, but its old Root Directory settings should not be restored without an explicit decision to revert the application.

Local build: `pnpm install --frozen-lockfile`, `pnpm run build`, `pnpm test` from this folder. Data sync requires the repository checkout and Python 3. The initial migration was checked against a clean checkout of current main: 102 frontend tests passed, and repeated sync produced identical hashes across 1,236 JSON files.

## Migration verified — 12 October 2026

- App commit: b655ad6f; workflow update: 60235e20; first automated data commit: 01994863.
- First full Actions run succeeded: https://github.com/petudesign/KorisLab/actions/runs/38223149288
- Git-backed production deployment is Ready: dpl_EiMpZzMjupB1HFqojf1dWjwGaFPw, https://korislab-aexanjavp-petudesigns-projects.vercel.app, aliased to https://korislab.vercel.app.
- Production data endpoints confirmed 12 verified women games / 108 fixtures and 21 verified men games / 204 fixtures. Browser overview confirmed the new metrics with no console errors; initial skeleton remains absent.
- Root Directory and restored null ignored-build rule were read back from the Vercel API. The Git push credential cannot update workflows; the existing authorized GitHub connector performed that single update successfully.
- The original local main history diverges from origin/main and contains user changes; it was not reset or rewritten. Local source/data/configuration copies were updated while preserving unrelated working changes. Use the clean release checkout for publication until that local history is deliberately reconciled.
