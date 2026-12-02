const $ = id => document.getElementById(id);
let lastAnalysis = null;
$("toggle").onclick = () => { const p=$("password"); p.type=p.type==="password"?"text":"password"; $("toggle").textContent=p.type==="password"?"Show":"Hide"; };
$("analyze").onclick = async () => {
  const password=$("password").value;
  const r=await fetch("/api/analyze",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({password})});
  const d=await r.json(); lastAnalysis=d;
  const cls=d.label==="Weak"?"bad":d.label==="Moderate"?"warn":"good";
  $("analysis").innerHTML=`<div class="metric ${cls}">${d.label}</div><p>Estimated entropy: <b>${d.entropy} bits</b> • Policy checks passed: <b>${d.score}/6</b></p><h3>Policy checks</h3>${d.checks.map(([n,ok])=>`<div class="check">${n} <span class="pill ${ok?"":"no"}">${ok?"PASS":"REVIEW"}</span></div>`).join("")}<h3>Recommendations</h3><ul>${d.suggestions.map(x=>`<li>${x}</li>`).join("")}</ul>`;
};
$("hashBtn").onclick=async()=>{const sample=$("sample").value;const r=await fetch("/api/hash-demo",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({sample})});const d=await r.json();$("hashResult").innerHTML=d.error||`<b>SHA-256</b><br><code>${d.sha256}</code><br><br><b>SHA-512</b><br><code>${d.sha512}</code><br><br><b>MD5 (legacy demo only)</b><br><code>${d.md5}</code><p class="sub">${d.warning}</p>`;};
$("policyBtn").onclick=async()=>{const r=await fetch("/api/policy-tests");const d=await r.json();$("policyResult").innerHTML=d.map(x=>`<div class="check"><b>${x.test}</b><p>${x.scenario}</p><span class="pill">Expected: ${x.expected}</span></div>`).join("");};
$("riskBtn").onclick=async()=>{const password=$("password").value;const r=await fetch("/api/risk",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({password})});const d=await r.json();$("riskResult").innerHTML=d.error||`<div class="metric">${d.entropy} bits</div><p>Illustrative search-space size: <b>${d.search_space}</b></p><p class="sub">${d.note}</p>`;};
$("reportBtn").onclick=async()=>{const r=await fetch("/api/report",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({password:$("password").value})});if(!r.ok){$("reportStatus").textContent="Could not generate report.";return;}const blob=await r.blob();const url=URL.createObjectURL(blob);const a=document.createElement("a");a.href=url;a.download="password_security_audit_report.json";a.click();URL.revokeObjectURL(url);$("reportStatus").textContent="Report download started.";};
