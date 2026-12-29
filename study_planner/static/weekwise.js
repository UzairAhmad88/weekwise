"use strict";
const courses = document.querySelector("#courses");
const add = document.querySelector("#add");

function refresh() {
  add.disabled = courses.children.length >= 6;
  [...courses.children].forEach((row, i) => {
    const [name, count] = row.querySelectorAll("input");
    name.setAttribute("aria-label", "Subject " + (i + 1));
    count.setAttribute("aria-label", "Sessions for subject " + (i + 1));
    const remove = row.querySelector("button");
    remove.setAttribute("aria-label", "Remove subject " + (i + 1));
    remove.disabled = courses.children.length === 1;
  });
}
add.addEventListener("click", () => {
  if (courses.children.length >= 6) return;
  const row = courses.firstElementChild.cloneNode(true);
  const [name, count] = row.querySelectorAll("input");
  name.value = "";
  count.value = 1;
  courses.append(row);
  refresh();
  name.focus();
});
courses.addEventListener("click", e => {
  if (e.target.matches(".remove") && courses.children.length > 1) {
    e.target.closest(".subject").remove();
    refresh();
    courses.lastElementChild.querySelector("input").focus();
  }
});
document.querySelector("#print").addEventListener("click", () => window.print());
refresh();

