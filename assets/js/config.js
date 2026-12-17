/* =====================================================================
   OUTSKIRT KIDS LAB — site settings
   This is the only file you need to edit to update the site.
   ===================================================================== */

window.OKL = {

  /* Contact form
     Messages go to contactEmail. Until web3formsKey is filled in, "Send"
     opens the visitor's email app with the message ready to send.
     Later (optional): get a free key at https://web3forms.com and paste it
     below so messages arrive without the visitor's email app. */
  contactEmail: "kelwync.w@gmail.com",
  web3formsKey: "",

  /* Social links shown in the footer. Leave "" to hide one. */
  social: {
    instagram: "",
    linkedin: "",
    email: ""
  },

  /* ---------------------------------------------------------------
     PROJECTS — newest first. To add one, copy a { ... } block.
     status: "LIVE" | "BETA" | "SOON" | "SOLD OUT" | "ARCHIVED"
     kind:   "PODCAST" | "APP" | "EVENT" | anything short
     page:   the project's own page (make a copy of podcast.html)
     --------------------------------------------------------------- */
  projects: [
    {
      code: "OKL/EXP-001",
      kind: "PODCAST",
      status: "SOON",
      date: "2027",
      name: "GenZ城市論壇",
      pitch: "A Cantonese talk show for Hongkongers and Macanese. Three hosts, one rule: nobody gets angry.",
      page: "podcast.html"
    }
  ],

  /* ---------------------------------------------------------------
     PODCAST page settings
     spotifyShowId: the part after /show/ in your Spotify show link,
       e.g. https://open.spotify.com/show/4rOoJ6Egrf8K2IrywzwOMk → "4rOoJ6Egrf8K2IrywzwOMk"
       Leave "" until the show is live — a "coming soon" box shows instead.
     platforms: leave url "" and the tag shows as "soon".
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
  }
};
