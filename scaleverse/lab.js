"use strict";
const $=id=>document.getElementById(id);
const n=256;
const field=new Float32Array(n*n);
for(let y=0;y<n;y++)for(let x=0;x<n;x++){
  const u=x/n,v=y/n;
  field[y*n+x]=Math.max(0,Math.min(1,.5+.21*Math.sin(21*u+4*v)+.15*Math.sin(54*v+7*u)+.14*Math.cos(130*u)*Math.sin(117*v)));
}
const color=v=>`rgb(${Math.round(17+160*v)},${Math.round(40+168*v)},${Math.round(52+135*v)})`;
function draw(id,side){
  const ctx=$(id).getContext("2d");
  for(let r=0;r<side;r++)for(let c=0;c<side;c++){
    const x0=Math.floor(c*n/side),x1=Math.floor((c+1)*n/side),y0=Math.floor(r*n/side),y1=Math.floor((r+1)*n/side);
    let sum=0;
    for(let y=y0;y<y1;y++)for(let x=x0;x<x1;x++)sum+=field[y*n+x];
    ctx.fillStyle=color(sum/((x1-x0)*(y1-y0)));
    ctx.fillRect(x0,y0,x1-x0,y1-y0);
  }
}
function observation(){const side=Number($("resolution").value);$("resolution-value").value=side;$("sample-count").textContent=side*side;draw("observed",side)}
draw("world",n);observation();
$("resolution").addEventListener("input",observation);
$("reset").addEventListener("click",()=>{$("resolution").value=8;observation()});
const cards=[...$("entries").querySelectorAll("article")];
function filter(){
 const search=$("search").value.toLowerCase().trim(),type=$("type").value,dim=$("dimension").value;
 let visible=0;
 for(const e of cards){const match=(!search||e.textContent.toLowerCase().includes(search))&&(!type||e.dataset.type===type)&&(!dim||e.dataset.dim==="all"||e.dataset.dim.split(" ").includes(dim));e.hidden=!match;if(match)visible++}
 $("results").textContent=`${visible} of ${cards.length} artifacts`;
}
$("filters").hidden=false;
for(const id of ["search","type","dimension"])$(id).addEventListener(id==="search"?"input":"change",filter);
for(const link of document.querySelectorAll("[data-filter]"))link.addEventListener("click",()=>{$("search").value="";$("type").value="";$("dimension").value=link.dataset.filter;filter()});
filter();
