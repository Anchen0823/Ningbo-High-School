const shapes = {
  sun:'<circle cx="12" cy="12" r="4.4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5"/>',
  dusk:'<path d="M2 17h20M6 21h12M12 5V2m-2.5 2.5L12 7l2.5-2.5M6 17a6 6 0 0 1 12 0M4 10l-2-2m18 2 2-2"/>',
  moon:'<path d="M21 13.2A9.2 9.2 0 1 1 10.8 3a7.7 7.7 0 0 0 10.2 10.2Z"/><path d="M17 3v5m-2.5-2.5h5"/>',
  info:'<circle cx="12" cy="12" r="9.2"/><path d="M12 11v5m0-9v.1" stroke-width="2.3"/>',
  full:'<path d="M3 9V4h5m8 0h5v5M3 15v5h5m8 0h5v-5"/>',
  exit:'<path d="M8 3v5H3m18 0h-5V3M3 16h5v5m8 0v-5h5"/>',
  close:'<path d="M6 6l12 12M6 18 18 6"/>',
  pin:'<path d="M19.5 10c0 5.3-7.5 12-7.5 12S4.5 15.3 4.5 10a7.5 7.5 0 1 1 15 0Z"/><circle cx="12" cy="10" r="2.6"/>',
  orbit:'<path d="M19 7c2 .9 3 2.4 3 4 0 3.3-4.4 6-10 6S2 14.3 2 11c0-2.6 3.5-5.7 11-5.7M10 2l3.4 3.3L10 9"/><path d="M12 13v8"/>',
  plan:'<path d="M2.5 6 9 3l6 3 6.5-3v15L15 21l-6-3-6.5 3ZM9 3v15m6-12v15"/>',
  plus:'<path d="M12 5v14M5 12h14"/>',minus:'<path d="M5 12h14"/>',
  move:'<path d="M12 2v20M2 12h20M9 5l3-3 3 3m-6 14 3 3 3-3M5 9l-3 3 3 3m14-6 3 3-3 3"/>',
  drag:'<path d="M7 13V6a1.5 1.5 0 0 1 3 0v5-7a1.5 1.5 0 0 1 3 0v7-5a1.5 1.5 0 0 1 3 0v6-3a1.5 1.5 0 0 1 3 0v6a7 7 0 0 1-12 5l-4-6c-.9-1.5.5-3 2-2l2 2"/>',
  mouse:'<rect x="5" y="2" width="14" height="20" rx="7"/><path d="M12 6v4"/>',
  campus:'<path d="m2 8 10-5 10 5-10 5zM2 12l10 5 10-5M2 16l10 5 10-5"/>',
  gate:'<path d="M2 20h20M4 20V9h16v11M2 9h20V5H2ZM8 20v-7h8v7M12 13v7M8 5V3h8v2"/>',
  school:'<path d="M2 21h20M4 21V9h16v12M2 9l10-6 10 6ZM10 21v-5h4v5M8 12h.3m3.7 0h.3m3.7 0h.3M7 16v1m10-1v1"/>',
  science:'<path d="M8 21v-4l3-4 2 1-1 3h3a4 4 0 0 0 3-6M5 21h15M4 17h5M13 2l4 3-6 8-4-3ZM6 12l3 2M15 4l1.5-2"/><circle cx="17" cy="10" r="2"/>',
  hall:'<ellipse cx="12" cy="7" rx="9.5" ry="4"/><path d="M2.5 7v10c1.5 5.3 17.5 5.3 19 0V7M6 11v8m4-8v9m4-9v9m4-9v8"/>',
  home:'<path d="M2 21h20M4 21V4h11v17m0-12h5v12M7.5 8h.2m3.6 0h.2m-4 4h.2m3.6 0h.2M8 21v-5h3v5m6.5-8h.2m-.2 4h.2"/>',
  sports:'<rect x="2" y="5" width="20" height="14" rx="1.5"/><path d="M2 9h3v6H2m20-6h-3v6h3M12 5v14"/><circle cx="12" cy="12" r="3"/>',
  ball:'<circle cx="12" cy="12" r="9.5"/><path d="M5.3 5.3 18.7 18.7M5.3 18.7 18.7 5.3M2.5 12a9.5 9.5 0 0 1 9.5 9.5M12 2.5a9.5 9.5 0 0 0 9.5 9.5"/>',
  food:'<path d="M4 3v6q3 5 6 0V3M7 3v18m12-18c-4 2-5 7-5 10h5m0-10v18"/>'
}
export const icon = id => `<svg viewBox="0 0 24 24" stroke="currentColor" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${shapes[id]}</svg>`

