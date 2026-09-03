Development Workflow
====================

Recommended workflow:

- Use a local Nextcloud instance (Docker or VM).
- Place the app in ``apps-extra/``.
- Enable the app using ``occ app:enable dailyverses``.
- Use browser developer tools for JavaScript debugging.
- Use ``nextcloud.log`` for server-side debugging.
- No build step is required for JavaScript (plain ES6).
