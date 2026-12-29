"use strict";
const planForm = document.querySelector("form");
const board = document.querySelector(".days");
const dayNames = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"];
function element(tag, klass, value) {
  const node = document.createElement(tag);
  node.className = klass;
  node.textContent = value;
  return node;
}
planForm.addEventListener("input", () => {
  for (const field of courses.querySelectorAll('[name="subject"]')) field.setCustomValidity("");
});
planForm.addEventListener("submit", event => {
  event.preventDefault();
  const length = Number(planForm.elements.minutes.value);
  const days = Number(planForm.elements.days.value);
  const slots = Array.from({length:days}, () => []);
  const names = new Set();
  let cursor = 0, total = 0;
  for (const [color, row] of [...courses.children].entries()) {
    const [input, count] = row.querySelectorAll("input");
    const subject = input.value.trim().replace(/\s+/g, " ");
    const key = subject.toLowerCase();
    if (!subject || names.has(key)) {
      input.setCustomValidity(subject ? "Give each subject a different name." : "Enter a subject name.");
      input.reportValidity();
      return;
    }
    names.add(key);
    for (let n = 0; n < Number(count.value); n++) {
      const weight = i => slots[i].length * 2 * days +
        (slots[i].some(s => s.color === color) ? days : 0) + (i - cursor + days) % days;
      let chosen = 0;
      for (let i=1; i<days; i++) if (weight(i) < weight(chosen)) chosen = i;
      slots[chosen].push({subject, color});
      cursor = (chosen + 1) % days;
      total++;
    }
  }
  board.replaceChildren();
  slots.forEach((items, i) => {
    const day = element("div","day","");
    const group = element("div","slots","");
    for (const item of items) group.append(element("span","slot c"+item.color,item.subject));
    if (!items.length) group.append(element("span","off","Rest day"));
    day.append(element("h3","",dayNames[i]),group,element("span","duration",items.length * length+" min"));
    board.append(day);
  });
  const minutes = total * length;
  const hours = Math.floor(minutes / 60);
  const time = [hours ? hours+"h" : "", minutes%60 ? minutes%60+"m" : ""].filter(Boolean).join(" ");
  document.querySelector("#week-title").textContent = "Your week";
  document.querySelector(".top p").textContent = total + (total===1 ? " session" : " sessions") + "  ·  " + time + " total   ·   " + length + " min each";
  document.querySelector("#week").scrollIntoView({block:"nearest"});
});
for (const link of document.querySelectorAll("header a")) {
  link.addEventListener("click", event => {
    event.preventDefault();
    planForm.reset();
    window.location.reload();
  });
}
courses.addEventListener("click", () => {
  for (const field of courses.querySelectorAll('[name="subject"]')) field.setCustomValidity("");
});
planForm.querySelector(".submit").disabled = false;
