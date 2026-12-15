import * as T from 'three'
import { OrbitControls } from 'three/addons/controls/OrbitControls.js'
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js'
import { icon } from './icons.js'

const $ = s => document.querySelector(s)
const $$ = s => [...document.querySelectorAll(s)]
const canvas = $('#view')
const V = T.Vector3
const rad = T.MathUtils.degToRad
const point = (x,y,h) => new V(x,h,-y)
const worldUp = new V(0,1,0)
const [centerX,centerY]=[-100,50]
const center=point(centerX,centerY,0)
const compact=()=>innerWidth<=680
const pressed=(el,v)=>el.setAttribute('aria-pressed',v)
const views = [
  // name, icon/hash, focus easting/northing/height, azimuth, elevation, view width
  ['全景','campus',centerX,centerY,2,161,41,590],
  ['校门','gate',-196,133,7,178,19,151],
  ['教学区','school',-163,65,8,36,31,158],
  ['科技楼','science',-238,41,10,-32,23,121],
  ['报告厅','hall',-105,140,6,23,27,113],
  ['生活区','home',-47,36,6,50,35,203],
  ['运动场','sports',69,14,1,67,44,254],
  ['球场','ball',24,140,1,-154,46,243],
  ['食堂','food',-31,-29,6,-25,30,111],
]
const markers=[
  [1,-196,157,7,'北门广场'],[2,-159,70,24,'教学楼'],[4,-110,142,14],[5,-43,55,22,'宿舍区'],
  [6,72,8,2,'田径场'],[3,-246,34,24],[7,13,138,2,'篮球场'],[8,-29,-29,17]
]
const presets={
  day:   ['#fff4dd','#f0f7ff','#d6c7b7',2.16,1.89, 190,340,-230,0],
  dusk:  ['#ffaf65','#ffdfd1','#ad8ba0',2.85,1.54,-350,180,50,.42],
  night: ['#8cbbff','#8abffa','#716db3',.74,.82,80,290,-170,1]
}
let renderer,scene,camera,controls,sun,sky,model,ao,nightMap,glows,flight,selected=0,dirty=true,ready=false
let auto=false,labels=true,plan=false,moved=false
let light='day', previous=0
const uniforms={ light:{value:0}, t:{value:0} }
const pos=new V()
const bboxPoints=[[-345,-8],[-344,27],[-266,195],[-222,233],[-149,203],[-140,189],[134,189],[142,-55],[117,-112],[88,-148],[-315,-18]]

function fail(error) {
  console.error(error)
  document.body.classList.add('fallback')
  $('#loader').innerHTML='<img src="./preview.png" alt="宁波中学校园全景"><p>三维场景加载失败，当前显示预览图。请检查网络或 WebGL 支持。 <a href="./">重新载入</a></p>'
}
function boot(){
  renderer=new T.WebGLRenderer({canvas,alpha:true,antialias:true,powerPreference:'high-performance'})
  renderer.shadowMap.enabled=true
  renderer.shadowMap.type=T.PCFSoftShadowMap
  renderer.shadowMap.autoUpdate=false
  scene=new T.Scene()
  camera=new T.PerspectiveCamera(32,innerWidth/innerHeight,.3,2500)
  controls=new OrbitControls(camera,canvas)
  controls.enableDamping=true
  controls.dampingFactor=.11
  controls.maxPolarAngle=rad(87)
  controls.panSpeed=.83
  controls.rotateSpeed=.69
  controls.zoomSpeed=1.18
  controls.minDistance=12
  controls.maxDistance=2300
  controls.screenSpacePanning=false
  controls.addEventListener('change',()=>{dirty=true})
  controls.addEventListener('start',()=>{stopMotion();moved=true})
  sky=new T.HemisphereLight()
  sun=new T.DirectionalLight()
  sun.castShadow=true
  const shadow=sun.shadow
  const size=Math.min(renderer.capabilities.maxTextureSize,compact()?2048:4096)
  shadow.mapSize.set(size,size)
  Object.assign(shadow.camera,{left:-343,right:343,top:322,bottom:-322,near:1,far:921})
  shadow.camera.updateProjectionMatrix()
  shadow.bias=-.00009
  shadow.normalBias=.137
  sun.target.position.copy(center)
  scene.add(sun.target,sun,sky)
  buildUI()
  setLight('day')
  addShadow()
  const initial=Math.max(0,views.findIndex(a=>a[1]===location.hash.slice(1)))
  resize()
  go(initial,true)
  const loader=new GLTFLoader().setMeshoptDecoder(MeshoptDecoder)
  Promise.all([
    loader.loadAsync('./campus.glb',e=>{
      if(e.total) $('#loader i').style.width=(10+85*e.loaded/e.total)+'%'
    }),
    new T.TextureLoader().loadAsync('./contact.png'),
    fetch('./lamps.json').then(r=>r.json())
  ]).then(([g,tex,lamps])=>{
    makeLights(lamps)
    ao=tex
    model=g.scene
    const seen=new Set()
    model.traverse(o=>{
      if(!o.isMesh)return
      o.castShadow=o.receiveShadow=true
      if(!seen.has(o.material)){
        seen.add(o.material)
        finish(o.material)
      }
    })
    scene.add(model)
    renderer.shadowMap.needsUpdate=true
    $('#loader').hidden=true
    ready=true
    requestAnimationFrame(tick)
  }).catch(fail)
}

// Match the footprint shadow to the irregular riverbank rather than a rectangle.
function addShadow(){
  const c=document.createElement('canvas')
  c.width=c.height=1024
  const ctx=c.getContext('2d')
  ctx.fillStyle='#133650'
  for(const [blur,alpha] of [[33,.38],[12,.24]]) {
    ctx.filter='blur('+blur+'px)'
    ctx.globalAlpha=alpha
    ctx.beginPath()
    bboxPoints.forEach(([x,y])=>ctx.lineTo(512+(x-centerX)*1.52,512-(y-centerY)*1.52))
    ctx.closePath()
    ctx.fill()
  }
  const tex=new T.CanvasTexture(c)
  const ground=new T.Mesh(new T.PlaneGeometry(674,674),new T.MeshBasicMaterial({map:tex,transparent:true,depthWrite:false}))
  ground.rotation.x=-Math.PI/2
  ground.position.copy(center).add(new V(-3,-15,4))
  scene.add(ground)
}

function makeLights(lamps){
  const map=document.createElement('canvas')
  map.width=map.height=1024
  const ctx=map.getContext('2d')
  ctx.fillStyle='black'
  ctx.fillRect(0,0,1024,1024)
  function pool(x,y,r,amount){
    const X=2*(x+360),Y=2*(322-y)
    const grad=ctx.createRadialGradient(X,Y,0,X,Y,2*r)
    grad.addColorStop(0,'rgba(255,255,255,'+amount+')')
    grad.addColorStop(.45,'rgba(255,255,255,'+amount*.6+')')
    grad.addColorStop(1,'rgba(255,255,255,0)')
    ctx.fillStyle=grad
    ctx.fillRect(X-2*r,Y-2*r,4*r,4*r)
  }
  const glow=document.createElement('canvas')
  glow.width=glow.height=64
  const g=glow.getContext('2d')
  const halo=g.createRadialGradient(32,32,0,32,32,32)
  for(const [t,a] of [[0,1],[.16,.55],[.37,.19],[1,0]])halo.addColorStop(t,'rgba(255,203,117,'+a+')')
  g.fillStyle=halo;g.fillRect(0,0,64,64)
  const geometry=new T.BufferGeometry().setFromPoints(lamps.map(([x,y,z])=>point(x,y,z)))
  glows=new T.Points(geometry,new T.PointsMaterial({map:new T.CanvasTexture(glow),transparent:true,depthWrite:false,blending:T.AdditiveBlending,size:15}))
  scene.add(glows)
  for(const [x,y] of lamps)pool(x,y,9,.69)
  for(const x of [-230,-211,-196,-181,-162])pool(x,126,12,.7)
  for(const x of [-213,-196,-179])pool(x,175,12,.56)
  for(const y of [22,60,97])for(const x of [-170,-150])pool(x,y,14,.44)
  for(const y of [4,41,79])for(const x of [-74,-22])pool(x,y,15,.38)
  for(const [x,y] of [[-108,122],[-29,-8],[-196,146],[-220,25],[-246,25]])pool(x,y,15,.63)
  nightMap=new T.CanvasTexture(map)
  glows.visible=light!=='day'
}
function finish(m){
  const glass=m.name==='Glass', lamp=m.name==='Lamp',water=m.name==='Water'
  m.roughness=glass?.32:water?.44:.86
  m.customProgramCacheKey=()=>m.name
  m.onBeforeCompile=s=>{
    Object.assign(s.uniforms,{contact:{value:ao},lamps:{value:nightMap},nightAmount:uniforms.light,waterTime:uniforms.t})
    s.vertexShader='varying vec3 vPlace;\n'+s.vertexShader.replace('#include <worldpos_vertex>',
       '#include <worldpos_vertex>\n vPlace = (modelMatrix*vec4(transformed,1.)).xyz;')
    s.fragmentShader='varying vec3 vPlace; uniform sampler2D contact, lamps; uniform float nightAmount; uniform float waterTime;\n'+s.fragmentShader
    const tweaks = glass?`
        float randomPane=fract(sin(dot(floor(vPlace*vec3(.24,.26,.24)),vec3(12.9898,78.233,26.133)))*43758.54);
        float lit=smoothstep(.28,.46,randomPane);
        outgoingLight+=nightAmount*lit*vec3(1.14,.70,.27)*(.49+.62*randomPane);
      `:lamp?`outgoingLight+=nightAmount*vec3(3.,1.8,.61);`:
      water?`
        float waves=sin(3.7*vPlace.z+sin(vPlace.x*.59+waterTime*.78)*1.5+waterTime*1.66);
        float shimmer=max(0.,waves)*max(0.,sin(vPlace.x*1.12+vPlace.z*.44+waterTime));
        outgoingLight+=pow(shimmer,5.)*.17*(1.-nightAmount*.8);
      `:''
    s.fragmentShader=s.fragmentShader.replace('#include <opaque_fragment>',`
      float ground=texture2D(contact,vec2((vPlace.x+360.)/512.,(190.-vPlace.z)/512.)).r;
      outgoingLight*=mix(ground,1.,smoothstep(.35,5.,vPlace.y));
      if(nightAmount>.0){
        float illum=texture2D(lamps,vec2((vPlace.x+360.)/512.,(190.-vPlace.z)/512.)).r;
        outgoingLight+=nightAmount*illum*vec3(1.,.57,.21)*diffuseColor.rgb*(1.-smoothstep(.3,6.,vPlace.y));
      }
      ${tweaks}
      #include <opaque_fragment>`)
  }
}
function setLight(k){
  light=k
  const [s,h,g,si,hi,x,y,z,n]=presets[k]
  sun.color.set(s)
  sun.position.copy(center).add(new V(x,y,z))
  sun.intensity=si
  sky.color.set(h)
  sky.groundColor.set(g)
  sky.intensity=hi
  uniforms.light.value=n
  if(glows){glows.visible=n>0;glows.material.opacity=n}
  document.body.dataset.time=k
  $$('[data-light]').forEach(b=>pressed(b,b.dataset.light===k))
  renderer.shadowMap.needsUpdate=dirty=true
}

function pose(i){
  const [, ,x,y,h,az,el,width]=views[i]
  const target=point(x,y,h)
  let a=rad(az),e=rad(el)
  const tan=Math.tan(rad(camera.fov)*.5)
  let d=width/(2*tan*Math.min(1.64,camera.aspect))
  if(i===0||plan){
    if(plan){a=rad(15);e=rad(89.95)}
    else if(camera.aspect<1){a=rad(76);e=rad(59)}
    if(!i){
      const eye=new V().setFromSphericalCoords(1,Math.PI/2-e,a)
      const X=new V().crossVectors(worldUp,eye).normalize(),Y=new V().crossVectors(eye,X)
      const marginX=compact()?.94:.87,marginY=compact()?.72:(plan?.68:.732)
      const pts=bboxPoints.map(([u,v])=>point(u,v,-6).sub(target))
      // Fit all corners, then balance the projected margins.
      for(let j=0;j<4;j++){
        d=Math.max(...pts.map(p=>p.dot(eye)+Math.max(Math.abs(p.dot(X))/(tan*camera.aspect*marginX),Math.abs(p.dot(Y))/(tan*marginY))))
        for(const [axis,extra] of [[X,.008],[Y,-.045]]){
          const spans=pts.map(p=>p.dot(axis)/(d-p.dot(eye)))
          const delta=(Math.max(...spans)+Math.min(...spans))*.5+tan*extra
          target.addScaledVector(axis,delta*d)
          for(const p of pts)p.addScaledVector(axis,-delta*d)
        }
      }
    }
  } else if(camera.aspect<1) d*=.82
  if(i===0) {
    // Keep the same framing, but orbit around the plaza level when zooming in.
    const extra=(target.y-2)/Math.sin(e)
    target.addScaledVector(new V().setFromSphericalCoords(1,Math.PI/2-e,a),-extra)
    d+=extra
  }
  return {target,a,e,d}
}
function setCamera(t,a,e,d){
  controls.target.copy(t)
  camera.position.setFromSphericalCoords(d,Math.PI/2-e,a).add(t)
  camera.lookAt(t)
  controls.update()
  dirty=true
}
function travel(dest,instant=false){
  flight=null
  controls.enableDamping=false
  controls.update()
  controls.enableDamping=true
  const original=controls.getAzimuthalAngle()
  const diff=dest.a-original
  dest.a=original+Math.atan2(Math.sin(diff),Math.cos(diff))
  if(instant||matchMedia('(prefers-reduced-motion: reduce)').matches) setCamera(dest.target,dest.a,dest.e,dest.d)
  else flight={time:performance.now(),from:controls.target.clone(),a:original,e:Math.PI/2-controls.getPolarAngle(),d:controls.getDistance(),dest}
}
function animate(now){
  const {time,from,a,e,d,dest}=flight
  const t=T.MathUtils.clamp((now-time)/1150,0,1)
  const u=t*t*(3-2*t)
  const lerp=(x,y)=>x+(y-x)*u
  const arc=Math.sin(u*Math.PI)*Math.min(1,from.distanceTo(dest.target)/200)
  setCamera(from.clone().lerp(dest.target,u),lerp(a,dest.a),Math.min(1.57,lerp(e,dest.e)+arc*.15),lerp(d,dest.d)+arc*72)
  if(t===1)flight=null
}
function stopMotion(){
  auto=plan=false
  pressed($('#rotate'),false)
  pressed($('#map'),false)
  flight=null
}
function go(i,immediate=false){
  stopMotion()
  selected=i
  document.body.classList.toggle("closeup",i>0)
  moved=false
  $$('#tour button').forEach((b,j)=>pressed(b,j===(i===7?6:i===8?5:i)))
  if(!immediate)history.replaceState(null,'',i?'#'+views[i][1]:location.pathname+location.search)
  travel(pose(i),immediate)
  dirty=true
}
function zoom(k){
  stopMotion()
  moved=true
  const v=camera.position.clone().sub(controls.target)
  v.setLength(T.MathUtils.clamp(v.length()*k,controls.minDistance,controls.maxDistance))
  camera.position.copy(controls.target).add(v)
  controls.update()
}
function resize(){
  const w=innerWidth,h=innerHeight
  renderer.setPixelRatio(Math.min(devicePixelRatio,2,Math.sqrt(4.6e6/(w*h))))
  renderer.setSize(w,h,false)
  camera.aspect=w/h
  camera.updateProjectionMatrix()
  if(!moved)travel(pose(selected),true)
  dirty=true
}
function updatePins(){
  $('#compass svg').style.transform='rotate('+(-15+T.MathUtils.radToDeg(controls.getAzimuthalAngle()))+'deg)'
  if(!labels)return
  const busy=[]
  const dist=controls.getDistance()
  for(const [j,pin] of $$('.pin').entries()){
    const [i,x,y,h]=markers[j]
    pos.copy(point(x,y,h))
    const range=pos.distanceTo(controls.target)
    pos.project(camera)
    const X=(1+pos.x)*innerWidth/2,Y=(1-pos.y)*innerHeight/2
    const visible= (i!==selected || moved ||plan) && (dist>530 || range<dist*.38) && pos.z<1 && pos.z>0 &&
        X>48 && X<innerWidth-48 && Y>(compact()?122:155) && Y<innerHeight-110 &&
        !(compact()&&X>innerWidth-94&&Y>innerHeight-309) &&
        !busy.some(([x0,y0])=>Math.abs(X-x0)<(compact()?77:100)&&Math.abs(Y-y0)<(compact()?46:59)) &&
        (dist>225 || plan) && (!compact()||j<5||dist<494)
    pin.hidden=!visible
    if(visible){
      busy.push([X,Y])
      pin.style.transform='translate3d('+Math.round(X)+'px,'+Math.round(Y-20)+'px,0) translate(-50%,-100%)'
    }
  }
}
function tick(now){
  requestAnimationFrame(tick)
  const dt=Math.min(.06,(now-previous)/1000)
  previous=now
  if(flight)animate(now)
  else {
    if(auto){
      const v=camera.position.clone().sub(controls.target).applyAxisAngle(worldUp,dt*.097)
      camera.position.copy(controls.target).add(v)
    }
    controls.update()
    const target=controls.target
    const delta=target.clone().clamp(new V(-331,0,-220),new V(136,35,135)).sub(target)
    if(delta.lengthSq()>0){
      target.add(delta)
      camera.position.add(delta)
      dirty=true
    }
  }
  const d=controls.getDistance()
  camera.near=Math.max(.15,d/80)
  if(moved)document.body.classList.toggle('closeup',d<560)
  camera.far=Math.max(1100,d+1050)
  if(dirty || (d<390&&now*.001-uniforms.t.value>.085)){
    camera.updateProjectionMatrix()
    camera.updateMatrixWorld()
    uniforms.t.value=now*.001
    updatePins()
    renderer.render(scene,camera)
    dirty=false
  }
}

function buildUI(){
  $$('[data-icon]').forEach(el=>el.insertAdjacentHTML('afterbegin',icon(el.dataset.icon)))
  $$('[data-light]').forEach(el=>el.onclick=()=>setLight(el.dataset.light))
  for (let i=0;i<7;i++){
    const b=document.createElement('button')
    b.innerHTML=icon(views[i][1])+views[i][0]
    b.onclick=()=>go(i)
    $('#tour').append(b)
  }
  markers.forEach(([i,,,,name])=>{
    const b=document.createElement('button')
    b.className='pin'; b.hidden=true
    b.innerHTML=icon(views[i][1])+(name||views[i][0])
    b.onclick=()=>go(i)
    $('#pins').append(b)
  })
  $('#labels').onclick=e=>{
    labels=!labels
    pressed(e.currentTarget,labels)
    $('#pins').hidden=!labels
    dirty=true
  }
  $('#map').onclick=()=>{
    const prior=plan
    stopMotion()
    plan=!prior
    pressed($('#map'),plan)
    selected=0
    document.body.classList.remove("closeup")
    moved=false
    history.replaceState(null,'',location.pathname+location.search)
    $$('#tour button').forEach((b,i)=>pressed(b,i===0))
    travel(pose(0))
  }
  $('#rotate').onclick=()=>{
    const prior=auto
    stopMotion()
    auto=!prior
    moved=true
    pressed($('#rotate'),auto)
  }
  $('#plus').onclick=()=>zoom(.75)
  $('#minus').onclick=()=>zoom(4/3)
  $('#compass').onclick=()=>{
    stopMotion()
    moved=true
    travel({target:controls.target.clone(),a:rad(15),e:Math.PI/2-controls.getPolarAngle(),d:controls.getDistance()})
  }
  if(!document.fullscreenEnabled)$('#fullscreen').hidden=true
  $('#fullscreen').onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()
  document.onfullscreenchange=()=>{
    $('#fullscreen').innerHTML=icon(document.fullscreenElement?'exit':'full')
    $('#fullscreen').title=document.fullscreenElement?'退出全屏':'全屏'
  }
  $('#help').onclick=()=>$('#about').showModal()
  $('#close').onclick=()=>$('#about').close()
  $('#about').onclick=e=>{
    const r=e.target.getBoundingClientRect()
    if(e.target===$('#about')&&(e.clientX<r.left||e.clientY<r.top||e.clientX>r.right||e.clientY>r.bottom))e.target.close()
  }
  window.onresize=resize
  window.onhashchange=()=>go(Math.max(0,views.findIndex(v=>v[1]===location.hash.slice(1))))
  window.onkeydown=e=>{
    if($('#about').open||e.altKey||e.ctrlKey||e.metaKey)return
    if(e.key==='Home')go(0)
    if(e.key==='+'||e.key==='=')zoom(.8)
    if(e.key==='-')zoom(1.25)
  }
  canvas.ondblclick=e=>{
    if(!ready)return
    const ray=new T.Raycaster()
    ray.setFromCamera(new T.Vector2(e.clientX/innerWidth*2-1,1-e.clientY/innerHeight*2),camera)
    const hit=ray.intersectObject(model)[0]
    if(!hit)return
    stopMotion(); moved=true
    travel({target:hit.point,a:controls.getAzimuthalAngle(),e:Math.PI/2-controls.getPolarAngle(),d:Math.max(16,controls.getDistance()*.42)})
  }
}
try{boot()}catch(e){fail(e)}
