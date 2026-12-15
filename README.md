# 宁波中学 · 三维校园漫游

[在线打开校园](https://anchen0823.github.io/Ningbo-High-School/)　·　[校门视角](https://anchen0823.github.io/Ningbo-High-School/#gate)　·　[下载 Blender 源文件](https://github.com/Anchen0823/Ningbo-High-School/raw/refs/heads/main/Ningbo-High-School.blend)

![从北门一侧俯瞰校园](public/preview.png)

这是浙江省宁波中学学府路 61 号校区的非官方外观模型。使用 Blender 4.5 LTS 创建，以米为单位，在网页中用 Three.js 渲染。

## 在校园里走走

选择底部的分区视角，或直接点击地标。拖动可旋转，右键拖动可平移，滚轮可缩放。双击场景中的位置可以拉近查看。手机上可双指平移和捏合。点击指北针可将北方转到屏幕上方，点击「全景」或按 Home 可回到起始视角。右边的工具可开关地标、切换俯视和自动环绕。

- 北门广场有金字校名墙、NBZX 绿篱、旗杆、圆形花坛和玻璃连桥。
- 教学区包括高一至高三教学楼、行政楼、科技楼、内院、连廊、石碑和露天阶梯。
- 生活区包括五幢宿舍区建筑、教职工宿舍和食堂。
- 文体区包括报告厅、音乐楼、蓝色八道跑道、足球场、西看台、两排球场和小足球场。
- 河岸、道路、树木、灯具、自行车和人物用于表现校园环境。人物与车辆均为虚构的比例参照。

### 还原范围

校界和主要建筑平面依据公开地图，并对照 2025 年 9 月卫星影像。立面参考不同时期的照片。楼高、屋面设备、部分建筑用途、道路和绿化均有估算。南排小球场以排球场示意，储才桥及庭院小景的位置为艺术化安排。校徽图形经过简化，日照和夜灯是模拟效果。未建室内空间，未纳入东侧相邻的兴宁中学。模型不适合作为测绘、施工或导航依据。

## 打开与修改

直接用 Blender 4.5 或较新版本打开 [Ningbo-High-School.blend](Ningbo-High-School.blend)。模型按区域和材质整理为集合与网格。表面颜色保存在面角属性 `Pigment`，在实体视图中选择顶点颜色，或使用材质预览。校名文字已经转为网格。只有重新运行建模脚本时才需要字体。

使用 Node.js 22.12 以上版本本地预览网页。

```sh
npm ci
npm run dev
```

`npm run build` 会将静态站点输出至 `docs/`，GitHub Pages 读取 main 分支的该目录。网页使用本仓库内的模型、解码器、光照贴图及样式，不依赖外部 CDN。浏览器需要支持 WebGL 2。

### 从建模脚本重新生成

下面的命令会覆盖根目录的 Blender 文件和网页模型。若已有手动修改，先将其另存为独立文件。在已完成 `npm ci` 的项目根目录执行，确保 Blender 4.5 LTS 可以通过命令行启动，系统 Python 安装了 NumPy 和 Pillow。默认字体路径是 Windows 的 `C:\Windows\Fonts\simkai.ttf`，也可以设置环境变量 `CAMPUS_FONT` 指向支持简繁中文的 TrueType 字体。

```sh
blender -b --factory-startup --python-exit-code 1 -P model/build.py
python model/contact.py
npx gltf-transform meshopt output/campus.glb public/campus.glb --quantize-position 16 --level high
npm run build
```

| 文件 | 内容 |
| --- | --- |
| `model/geom.py` | 网格、局部坐标变换、顶点颜色及文字 |
| `model/architecture.py` | 建筑主体、立面、屋顶、连廊 |
| `model/siteplan.py` | 校门、广场、河道、道路、景观与配景 |
| `model/sports.py` | 运动场地、标线、看台和球架 |
| `model/contact.py` | 地面环境遮蔽贴图 |
| `src/main.js` | 相机、地标、交互和光照 |

## 资料与署名

- [宁波市教育局学校介绍](https://jyj.ningbo.gov.cn/art/2025/7/7/art_1229884677_58921798.html)提供校名、校址及创办年份。
- 地图数据 © [OpenStreetMap 贡献者](https://www.openstreetmap.org/copyright)。[校区范围](https://www.openstreetmap.org/way/1330141820)及[整理后的平面数据](model/footprints.json)按 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) 提供。数据包含 way ID、名称或示意分类、包围盒和轮廓。平面采用局部近似投影，以 WGS84 经度 121.5615444、纬度 29.8063832 为原点，经纬差分别乘以 96680 和 110840 后逆时针旋转 15°。模型中的建筑适当规整为正交形状。
- [Esri World Imagery](https://www.arcgis.com/home/webmap/viewer.html?center=121.5618,29.8072&level=18&basemap=satellite) 的 Vantor WorldView-2 影像用于核对建筑、球场和河岸，采集于 2025 年 9 月 17 日。
- [校门正面照片](https://commons.wikimedia.org/wiki/File:Ningbo_Zhongxue.jpg)、[校门广场](https://www.sohu.com/a/286505165_696330)、[校园景观](https://www.sohu.com/a/228090096_395053)、[校庆记录](https://www.sohu.com/a/270382259_696330)用于外观参考。仓库没有收录参考照片或卫星底图。
- [艺术楼维修公告](https://zwb.ningbo.gov.cn/art/2023/12/6/art_1229721829_258279.html)与[学生宿舍工程公告](https://zwb.ningbo.gov.cn/art/2023/5/25/art_1229721825_218964.html)用于校对建筑类型。
- [网页第三方代码许可](public/THIRD_PARTY.txt)包含 Three.js 和 meshoptimizer 的版权声明。

