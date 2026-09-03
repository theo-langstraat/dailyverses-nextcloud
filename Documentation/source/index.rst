Dailyverses for Nextcloud
=========================

:App key:
   dailyverses

:Version:
   |release_dv_nc|

:Language:
   en

:Author:
   |author|

:License:
   This document is published under the
   `Open Publication License <https://www.opencontent.org/openpub/>`__.

:Rendered:
   |today|

----

This Nextcloud app provides a dashboard widget that displays a daily Bible verse from dailyverses.net on your Nextcloud
dashboard, with support for 26 languages and multiple Bible translations. The widget leverages the latest technologies available in Nextcloud 34 to ensure optimal performance and maintainability.

We gratefully acknowledge Tim from dailyverses.net for generously providing the necessary data free of charge.

Features
--------

- **Daily or random Bible verse** from `dailyverses.net`_
- **26 supported languages**
- **Multiple Bible translations**
- **Dashboard widget** for quick inspiration
- **Admin settings** for global defaults
- **Personal settings** for user-specific preferences
- Optional **links to full verse context**
- Lightweight, fast, and privacy-friendly (no tracking)

.. _dailyverses.net: https://dailyverses.net

Dashboard Widget
----------------

The widget displays:

- Today’s verse (or a random verse, if selected)
- Translation and language
- Optional link to dailyverses.net for full context

The widget updates automatically every day.  
In daily mode, the text is cached for one day.

Supported Languages
-------------------

The app supports 26 languages, including English, Dutch, German, Danish, and more.  
Translations are provided directly by dailyverses.net.

.. figure:: Screenshots/frontend-arabic.png
   :alt: Install App
   :class: with-shadow
   :width: 600px

   *Arabic*

The backend supports the languages German, English, Danish, and Dutch.

.. toctree::
   :maxdepth: 2
   :hidden:
   :caption: Contents:

   Installation/Index
   Configuration/Index
   BibleTranslations/Index
   Developers/Index
   ChangeLog/Index
