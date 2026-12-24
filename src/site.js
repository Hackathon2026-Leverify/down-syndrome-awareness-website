{const R=document.documentElement,$=i=>document.getElementById(i),nv=$('nv'),mb=$('mb'),dlg=$('share');
mb.onclick=()=>mb.setAttribute('aria-expanded',nv.classList.toggle('open'));
nv.addEventListener('click',e=>{if(e.target.closest('a')){nv.classList.remove('open');mb.setAttribute('aria-expanded',false)}});
if(dlg){document.querySelectorAll('.js-share').forEach(b=>b.onclick=()=>{$('s-m').hidden=true;const l=b.dataset[R.lang],w=$('s-w');if(l&&!w.value)w.value=l.replace('…',' ');dlg.showModal()});$('s-x').onclick=()=>dlg.close();
// Not connected yet: nothing is sent or stored. Every message must be reviewed before it appears.
$('sf').onsubmit=e=>{e.preventDefault();$('s-m').hidden=false}}
// To add a video: put its YouTube id in data-yt and remove "disabled". YouTube loads only after a click.
document.querySelectorAll('.vid').forEach(b=>b.onclick=()=>{const id=b.dataset.yt;if(!/^[\w-]{11}$/.test(id))return;const f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1';f.title=b.parentNode.querySelector('h3').innerText;f.allow='autoplay; encrypted-media; picture-in-picture';f.allowFullscreen=true;b.replaceWith(f)})}
