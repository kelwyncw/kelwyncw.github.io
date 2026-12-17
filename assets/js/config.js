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
        en: "A daily tarot reading on YouTube, plus a life forecast for the week ahead every Sunday.",
        zh: "YouTube 每日塔羅，逢星期日更有一週生活預測。"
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
        en: "A Cantonese talk show for Hongkongers and Macanese. 0 prep, 0 pressure, 0 anger.",
        zh: "專為香港及澳門聽眾而設的粵語清談節目。0 prep, 0 chur, 0嬲。"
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

  /* DAILY RESET TAROT — platform buttons (from linktr.ee/dailyresettarot)
     main: true = shown as a big button at the top of the page */
  tarot: {
    linktree: "https://linktr.ee/dailyresettarot",
    links: [
      { label: { en: "Today's reading on YouTube", zh: "YouTube 今日塔羅" }, platform: "YouTube", url: "https://www.youtube.com/@DailyResetTarot", main: true },
      { label: { en: "Sunday Reset: your week ahead", zh: "星期日一週預測" }, platform: "YouTube", url: "https://www.youtube.com/playlist?list=PLPTGCUf97HzI", main: true },
      { label: { en: "Weekly Stars podcast", zh: "Weekly Stars Podcast" }, platform: "Spotify", url: "https://open.spotify.com/show/4R14Eyit98D3VgG0cWjmU6" },
      { label: { en: "Instagram", zh: "Instagram" }, platform: "Instagram", url: "https://www.instagram.com/dailyresettarot" },
      { label: { en: "TikTok", zh: "TikTok" }, platform: "TikTok", url: "https://tiktok.com/@dailyresettarot" },
      { label: { en: "Pinterest", zh: "Pinterest" }, platform: "Pinterest", url: "https://www.pinterest.com/dailyresettarot/" }
    ]
  }
};
