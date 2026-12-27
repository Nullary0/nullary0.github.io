(() => {
 const $=id=>document.getElementById(id);
 const controls=document.querySelector('.policy-controls');
 const output=$('terminal-output');
 controls.hidden=false;
 controls.addEventListener('click',e=>{
  const b=e.target.closest('button[data-policy]');
  if(!b||b.getAttribute('aria-pressed')==='true')return;
  const all=b.dataset.policy==='all';
  controls.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));
  $('demo-status').textContent=all?'FAIL':'PASS';
  $('demo-status').classList.toggle('fail',all);
  $('demo-command').textContent='python matrixproof.py required-'+(all?'all':'supported')+'.json jobs.json';
  $('demo-count').textContent=all?'2/3 required jobs':'2/2 required jobs';
  $('demo-exit').textContent=all?'exit 1':'exit 0';
  $('mac-status').textContent=all?'cancelled':'extra';
  $('mac-status').className=all?'cancelled':'extra';
  $('demo-explanation').textContent=all?'The required macOS job was cancelled. The audit fails; cancellation does not establish a macOS code failure.':'Both required jobs passed. The cancelled macOS leg was outside this policy; this does not establish a successful overall workflow.';
  output.classList.remove('change');requestAnimationFrame(()=>requestAnimationFrame(()=>output.classList.add('change')));
 });
 const filters=document.querySelector('.filters'),projects=[...document.querySelectorAll('.project')];
 filters.hidden=false;
 filters.addEventListener('click',e=>{
  const b=e.target.closest('button[data-filter]');if(!b)return;
  filters.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));
  let count=0;projects.forEach(x=>{x.hidden=b.dataset.filter!=='all'&&x.dataset.category!==b.dataset.filter;if(!x.hidden)count++;});
  $('project-count').textContent=count+(count===1?' project':' projects');
 });
})();
