
(function(){var k='fawzia-theme';var saved=null;try{saved=localStorage.getItem(k)}catch(e){}
var theme=saved||(window.matchMedia&&window.matchMedia('(prefers-color-scheme: light)').matches?'light':'dark');
document.documentElement.setAttribute('data-theme',theme);
function sync(){var b=document.querySelector('[data-theme-toggle]');if(b){var dark=document.documentElement.getAttribute('data-theme')==='dark';b.setAttribute('aria-pressed',dark?'true':'false');b.setAttribute('aria-label',dark?'Switch to light mode':'Switch to dark mode');b.textContent=dark?'\u2600':'\u263E';}}
document.addEventListener('DOMContentLoaded',function(){sync();
var b=document.querySelector('[data-theme-toggle]');if(b){b.addEventListener('click',function(){var next=document.documentElement.getAttribute('data-theme')==='dark'?'light':'dark';document.documentElement.setAttribute('data-theme',next);try{localStorage.setItem(k,next)}catch(e){}sync();});}
var m=document.querySelector('[data-menu-toggle]');var nav=document.querySelector('nav.main');
if(m&&nav){m.addEventListener('click',function(){var open=nav.classList.toggle('open');m.setAttribute('aria-expanded',open?'true':'false');});}});
})();
