// Smooth entrance animation

window.onload = () => {

document.body.style.opacity="1";

}

window.addEventListener("scroll",()=>{

const nav=document.querySelector("nav");

if(window.scrollY>30){

nav.style.background="rgba(0,0,0,.4)";

}

else{

nav.style.background="rgba(255,255,255,.08)";

}

});