// Only for the one-file preview: shows one page at a time and switches language in place.
{const R=document.documentElement,$=i=>document.getElementById(i),home=$('home'),views=[...document.querySelectorAll('.view')];
function route(){let h=location.hash.slice(1);if(R.lang==='ur'&&$(h+'-ur'))h+='-ur';const el=$(h),v=el&&el.closest('.view');
home.hidden=!!v;views.forEach(x=>x.hidden=x!==v);if(el&&el!==v&&h!=='home')el.scrollIntoView({behavior:'instant'});else scrollTo({top:0,behavior:'instant'})}
$('lang').onclick=()=>{const u=R.lang==='en';R.lang=u?'ur':'en';R.dir=u?'rtl':'ltr'};addEventListener('hashchange',route);route()}
