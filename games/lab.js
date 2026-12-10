"use strict";
document.querySelectorAll(".filters").forEach(panel=>{
  const input=panel.querySelector("input"),select=panel.querySelector("select"),count=panel.querySelector(".count");
  const rows=[...panel.nextElementSibling.querySelectorAll("tbody tr")];
  function update(){
    const terms=input.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
    let visible=0;
    rows.forEach(row=>{
      const text=row.textContent.toLowerCase();
      const match=(!select.value||row.dataset.group===select.value)&&terms.every(term=>text.includes(term));
      row.hidden=!match;
      if(match)visible++;
    });
    count.textContent=visible+" of "+rows.length+" entries";
  }
  panel.hidden=false;
  input.addEventListener("input",update);
  select.addEventListener("change",update);
  update();
});
