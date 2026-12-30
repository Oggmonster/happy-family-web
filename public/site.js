{
  const LINKS = window.LINKS || {};
  const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const el = (tag, className, text) => Object.assign(document.createElement(tag), { className: className || "", textContent: text || "" });

  // ---- the ways to follow the game; only those that exist
  const DOORS = [["steam", "Wishlist on Steam"], ["youtube", "YouTube"], ["tiktok", "TikTok"], ["instagram", "Instagram"]].filter(([id]) => LINKS[id]);
  const follow = document.getElementById("to-follow");
  if (follow) follow.hidden = !DOORS.length;                                     // no sign to a place with nothing in it
  for (const row of document.querySelectorAll("[data-doors]")) {
    if (!LINKS.steam) row.append(el("span", "soon", "Coming to Steam. We are still packing."));
    for (const [id, text] of DOORS) {
      const a = el("a", id === "steam" ? "door first" : "door", text);
      a.href = LINKS[id];
      row.append(a);
    }
  }
  for (const spot of document.querySelectorAll("[data-mail]")) {
    if (!LINKS.email) continue;
    const a = el("a", "", LINKS.email);
    a.href = "mailto:" + LINKS.email;
    spot.append(spot.dataset.mail || " · ", a);
  }

  // ---- the stamps, in the inks of the game's passport
  const INKS = ["#23608f", "#a8342e", "#23744a", "#6a3a8c", "#a8620f"];
  const STAMPS = [["Bali", "DPS"], ["Japan", "HND"], ["South Korea", "ICN"], ["India", "BOM"], ["Kenya", "NBO"], ["Morocco", "RAK"], ["Spain", "BCN"], ["France", "CDG"],
    ["Italy", "FCO"], ["Great Britain", "LHR"], ["Russia", "SVO"], ["USA", "JFK"], ["Mexico", "MEX"], ["Peru", "LIM"], ["Brazil", "GIG"], ["Australia", "SYD"]];
  const stamps = document.getElementById("stamps");
  if (stamps) STAMPS.forEach(([country, code], i) => {
    const li = el("li", "", country);
    li.style.color = INKS[i % INKS.length];
    li.append(el("span", "", code));
    stamps.append(li);
  });

  // ---- clips play while they are seen, and can be stopped; the teaser has sound, so it waits to be asked
  const seen = new IntersectionObserver(entries => {
    for (const { target, isIntersecting } of entries) {
      if (isIntersecting && !target.stopped) target.play().catch(() => {});
      else target.pause();
    }
  }, { threshold: 0.35 });
  for (const clip of document.querySelectorAll("video:not([controls])")) {
    clip.stopped = calm;
    const button = el("button", "sign still", calm ? "Play" : "Pause");
    button.type = "button";
    button.setAttribute("aria-label", "Play or pause: " + clip.getAttribute("aria-label"));
    button.onclick = () => {
      clip.stopped = !clip.stopped;
      button.textContent = clip.stopped ? "Play" : "Pause";
      clip.stopped ? clip.pause() : clip.play();
    };
    clip.after(button);
    seen.observe(clip);
  }

  // ---- the family walks along with the reader, and the day passes
  const line = document.getElementById("line");
  if (line) {
    const HOURS = [[7, "Morning"], [11, "Midday"], [14, "Afternoon"], [18, "Evening"], [21, "Night"]];
    const STEPS = [0, 1, 0, 2];
    const SMALLEST = 11;
    const count = document.getElementById("count"), time = document.getElementById("time"), part = document.getElementById("part");
    const people = Array.from({ length: 12 }, (_, i) => {
      const one = el("i");
      one.style.setProperty("--c", i);
      return one;
    });
    // The leader goes first, to the right; the smallest comes last.
    line.append(...people.slice().reverse());
    people[SMALLEST].classList.add("away");

    let last = scrollY, waiting = false, rest;
    const stand = () => people.forEach(one => one.style.setProperty("--f", 0));
    const move = () => {
      waiting = false;
      const far = Math.max(1, document.documentElement.scrollHeight - innerHeight);
      const way = Math.min(1, Math.max(0, scrollY / far));
      const minutes = Math.round((7 * 60 + way * 15 * 60) / 10) * 10;
      time.textContent = String(Math.floor(minutes / 60)).padStart(2, "0") + ":" + String(minutes % 60).padStart(2, "0");
      part.textContent = HOURS.findLast(([from]) => minutes >= from * 60)[1];
      if (calm) return;
      line.style.transform = `translateX(${Math.round(way * Math.max(0, innerWidth - line.offsetWidth - (count.offsetWidth + 24)))}px)`;
      if (scrollY !== last) line.classList.toggle("back", scrollY < last);
      last = scrollY;
      people.forEach((one, i) => one.style.setProperty("--f", STEPS[(Math.floor(scrollY / 26) + i * 3) % 4]));
      clearTimeout(rest);
      rest = setTimeout(stand, 140);
    };
    addEventListener("scroll", () => { if (!waiting) { waiting = true; requestAnimationFrame(move); } }, { passive: true });
    addEventListener("resize", move);

    // ---- somebody is missing: the smallest has stopped somewhere on the page
    count.hidden = false;
    count.textContent = "11 of 12";
    const lost = el("button", "lost");
    lost.type = "button";
    lost.setAttribute("aria-label", "The smallest one has stopped here. Bring them along");
    lost.append(Object.assign(new Image(), { src: "/img/lost.png", alt: "" }));
    document.querySelector(".noon").append(lost);
    lost.onclick = () => {
      lost.remove();
      people[SMALLEST].classList.replace("away", "runs");
      count.textContent = "Twelve!";
      setTimeout(() => { count.textContent = "12 of 12"; }, 2600);
    };
    move();
    stand();
  }
}
