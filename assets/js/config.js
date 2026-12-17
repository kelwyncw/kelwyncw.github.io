/* =====================================================================
   OUTSKIRT KIDS LAB — site settings
   Edit this file to update projects, links and the podcast.
   Every text has an English (en) and Chinese (zh) version.
   ===================================================================== */

window.OKL = {

  /* "Get in touch" opens the visitor's email app addressed to this */
  contactEmail: "kelwync.w@gmail.com",

  /* Social links on the contact page and footer. Leave "" to hide one. */
  social: {
    instagram: "",
    linkedin: "",
    youtube: ""
  },

  /* ---------------------------------------------------------------
     PROJECTS — newest first. To add one, copy a { ... } block.
     status: "LIVE" | "BETA" | "SOON" | "SOLD OUT" | "ARCHIVED"
     page:   the project's own page file name (same name in /zh/)
     --------------------------------------------------------------- */
  projects: [
    {
      code: "OKL/EXP-002",
      kind: { en: "YouTube", zh: "YouTube" },
      status: "LIVE",
      date: "Dec 2026",
      name: { en: "Daily Reset Tarot", zh: "Daily Reset Tarot" },
      pitch: {
        en: "A daily tarot reading on YouTube. One pull, one prompt, a fresh start to your day.",
        zh: "YouTube 每日塔羅。每日一抽，一個提示，幫你嘅一日重新開始。"
      },
      page: "daily-reset-tarot.html"
    },
    {
      code: "OKL/EXP-001",
      kind: { en: "Podcast", zh: "Podcast" },
      status: "SOON",
      date: "2027",
      name: { en: "GenZ City Forum", zh: "GenZ城市論壇" },
      pitch: {
        en: "A Cantonese talk show for Hongkongers and Macanese. Three hosts, one rule: nobody gets angry.",
        zh: "為香港人同澳門人而設嘅廣東話清談節目。三個主持，一條規矩：唔准嬲。"
      },
      page: "podcast.html"
    }
  ],

  /* ---------------------------------------------------------------
     PODCAST — spotifyShowId: the part after /show/ in your Spotify
     show link. Leave "" until live. Platform url "" shows as "soon".
     --------------------------------------------------------------- */
  podcast: {
    spotifyShowId: "",
    platforms: [
      { name: "Spotify",        url: "" },
      { name: "Apple Podcasts", url: "" },
      { name: "YouTube",        url: "" },
      { name: "Pocket Casts",   url: "" },
      { name: "Amazon Music",   url: "" }
    ]
  },

  /* DAILY RESET TAROT links */
  tarot: {
    links: "https://linktr.ee/dailyresettarot",
    youtube: ""   /* optional: paste the YouTube channel link to add a direct button */
  }
};
