/* 광고 동의: 동의하면 맞춤 광고, 고르기 전에는 비맞춤 광고, 거부하면 광고 코드를 부르지 않습니다. */
(function(){"use strict";
var KEY="bookyear_cookie_consent",v=null,page=document.body.hasAttribute("data-ads");
try{v=localStorage.getItem(KEY)}catch(e){}
function set(x){try{localStorage.setItem(KEY,x)}catch(e){}location.reload()}
if(page&&v!=="declined"){if(v!=="accepted")(window.adsbygoogle=window.adsbygoogle||[]).requestNonPersonalizedAds=1;
var s=document.createElement("script");s.async=true;s.crossOrigin="anonymous";s.src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-2557338953436433";document.head.appendChild(s)}
function bar(){if(document.getElementById("consent"))return;var d=document.createElement("div");d.id="consent";d.setAttribute("role","region");d.setAttribute("aria-label","광고 쿠키 선택");
d.innerHTML='<p>맞춤 광고에 쿠키를 써도 될까요? <a href="/privacy.html#ads">자세히</a></p><div class="row"><button class="btn" type="button">동의</button><button class="btn ghost" type="button">거부</button></div>';
var b=d.querySelectorAll("button");b[0].onclick=function(){set("accepted")};b[1].onclick=function(){set("declined")};document.body.appendChild(d)}
if(page&&!v)bar();var st=document.getElementById("consent-state");
if(st){st.textContent=v==="accepted"?"지금은 맞춤 광고에 동의한 상태예요.":v==="declined"?"지금은 거부한 상태라 광고 코드를 부르지 않아요.":"아직 고르지 않았어요. 글이 있는 쪽에서 비맞춤 광고가 나올 수 있어요.";document.getElementById("consent-change").onclick=bar}
})();
