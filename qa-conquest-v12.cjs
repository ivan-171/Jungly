const assert=require('node:assert/strict'),F=require('./engine-v12').FV;
function quiet(){const s=F.create(11);s.heroes.forEach(h=>{h.dead=999;h.think=999});s.sites.forEach(v=>v.next=999);s.nextWagon=999;return s}
function ready(team,remaining){const s=quiet();s.sites.forEach((v,i)=>{v.team=i<remaining?1-team:team;v.shield=0});s.score=[500,500];s.score[team]=0;const v=s.sites[0];v.pressure=99.99;s.units.push({id:'test',type:'unit',team,x:v.x,y:v.y,hp:100,max:100,atk:6,speed:28,cd:0,goal:v.id});return s}
for(const team of [0,1]){
 const s=ready(team,1);F.step(s);assert.equal(s.sites.filter(v=>v.team===team).length,6);assert.equal(s.mode,'end');assert.equal(s.winner,team);assert.equal(s.reason,'Conquista total');assert(s.left>194);const t=s.t,score=s.score.slice();F.step(s);assert.equal(s.t,t);assert.deepEqual(s.score,score)
 const partial=ready(team,2);F.step(partial);assert.equal(partial.sites.filter(v=>v.team===team).length,5);assert.equal(partial.mode,'play');
 console.log('PASS real final capture, 5/6 continues, both factions',team)
}
const tie=quiet();tie.t=F.DURATION-F.DT/2;F.step(tie);assert.equal(tie.mode,'end');assert.equal(tie.winner,null);assert.equal(tie.reason,'Control territorial acumulado');console.log('PASS timer tie')
const scored=quiet();scored.score=[10,20];scored.t=F.DURATION-F.DT/2;F.step(scored);assert.equal(scored.winner,1);console.log('PASS timer score')
