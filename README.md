# Web前端静态网页综合项目（HTML5 + CSS3）

基于《Web前端开发项目化教程（第3版）》第 2～5 项目的 9 个指定页码任务（P53、66、78、95、99、107、115、119、137）制作的完整可运行页面项目。

纯 HTML + CSS，无任何第三方库、无构建步骤。

## 一、运行方式

**方式 1：直接打开**

双击根目录的 `index.html`，从作品集入口进入任意页面。

**方式 2：本地服务器（可选）**

```bash
cd web
python3 -m http.server 8000
# 浏览器访问 http://localhost:8000/
```

## 二、目录结构

```text
web/
├── index.html                  # 作品集入口（9 个页面导航）
├── README.md
├── css/
│   └── style.css               # 仅用于 index.html
├── html/
│   ├── gushi.html              # P53  任务2-2 制作古诗页面
│   ├── xinzhi.html             # P66  任务3-1 制作信纸页面
│   ├── fengjing.html           # P78  任务3-2 制作风景页面
│   ├── biansheng.html          # P95  4.1.5 同时使用多个变形函数
│   ├── daohangtiao.html        # P99  任务4-1 制作滑动的导航条
│   ├── biaodan.html            # P107 4.2.1 表单输入类型
│   ├── xueyuan.html            # P115 学员信息页面
│   ├── zazhi.html              # P119 任务4-5 制作电子杂志页面
│   └── qingchufudong.html      # P137 5.1.2 清除浮动
├── img/
│   ├── chishang.jpg            # 古诗页面背景（荷塘）
│   ├── Iceland.jpg             # 风景 / 杂志页面主图（冰岛极光）
│   ├── swiper.jpg              # 风景页面左右配图
│   ├── wendi.png / line.png    # 信纸底纹、横线（line.png 高 24px 与行高对应）
│   ├── topleft.png / topright.png / bottomleft.png / bottomright.png
│   └── bk.png                  # 风景页面 border-image 边框图
├── font/
│   ├── gushi.ttf               # 马善政毛笔楷书（Ma Shan Zheng，OFL 1.1）
│   └── OFL.txt                 # 字体许可
└── tools/
    └── gen_assets.py           # 图片素材生成脚本（Pillow）
```

## 三、页面清单

| 序号 | 页码 | 文件 | 任务 | 主要技术点 |
|---|---|---|---|---|
| 1 | P53 | `html/gushi.html` | 任务2-2 制作古诗页面 | `@font-face`、背景图铺满、`writing-mode: vertical-rl`、`text-shadow` |
| 2 | P66 | `html/xinzhi.html` | 任务3-1 制作信纸页面 | 6 张多重背景、`background-repeat/position/size`、行高与横线对应 |
| 3 | P78 | `html/fengjing.html` | 任务3-2 制作风景页面 | `border-image`、`border-radius`、浮动三栏 + 清除浮动 |
| 4 | P95 | `html/biansheng.html` | 4.1.5 同时使用多个变形函数 | `translate() rotate() scale()` 组合、`transform-origin` |
| 5 | P99 | `html/daohangtiao.html` | 任务4-1 制作滑动的导航条 | `transition`、时间函数、`-webkit-/-moz-/-ms-/-o-` 前缀 |
| 6 | P107 | `html/biaodan.html` | 4.2.1 表单输入类型 | 常用 + HTML5 新增 `input` 类型、验证属性 |
| 7 | P115 | `html/xueyuan.html` | 学员信息页面 | `range` 与 `output` 联动、`datalist`、`email`/`number` 验证 |
| 8 | P119 | `html/zazhi.html` | 任务4-5 制作电子杂志页面 | 三列多列布局、`column-span`、`::first-letter` 首字放大 |
| 9 | P137 | `html/qingchufudong.html` | 5.1.2 清除浮动 | 父级高度塌陷、`overflow: hidden`、`::after` 清除、额外标签 |

## 四、素材与字体说明

- `img/` 下所有图片均为 **`tools/gen_assets.py` 程序生成的原创示意图**，用于教学演示，不涉及第三方图片版权，可整体替换为真实照片（保持文件名不变即可）。
- `font/gushi.ttf` 为 Google Fonts 的 **Ma Shan Zheng（马善政毛笔楷书）**，遵循 SIL Open Font License 1.1，许可全文见 `font/OFL.txt`。
- 重新生成图片素材：

```bash
python3 -m pip install pillow
python3 tools/gen_assets.py
```

## 五、注意事项

1. **信纸页正文**：`html/xinzhi.html` 的书信正文为**教学示例文字**（页面和本文件均已标注），仅用于演示信纸样式，不是冰心《寄小读者》原文；如老师要求使用原文，请把 `.letter` 内的段落替换为教材文字即可，样式不受影响。
2. **古诗页竖排**：`writing-mode: vertical-rl` 加上 `-webkit-`、`-ms-` 前缀，现代 Chrome / Edge / Firefox 均支持；如版式有差异，可调整 `.poem` 的 `right` 与字号。
3. **滑动导航条**：`li` 默认 `transition: all 1s ease-out`（离开慢），`li:hover` 覆盖为 `all 200ms linear`（进入快），两个过渡必须分别写在两处才能实现“进快出慢”。
4. **清除浮动**：`html/qingchufudong.html` 中第 1 个演示故意不清除浮动，红色虚线即塌陷后的父盒子位置；第 2～4 个演示分别为 BFC、`::after`、额外标签三种解决方案。
5. **表单提交**：`biaodan.html` 的提交按钮通过 `onsubmit` 弹窗并 `return false`，不会跳转页面，但浏览器原生校验（`required`、`email`、`url`、`number` 范围）仍会先执行。
6. **响应式**：风景页、杂志页、表单页、入口页均做了窄屏适配；信纸页宽度使用 `min(380px, calc(100vw - 110px))` 避免小屏幕溢出。

## 六、浏览器兼容

页面按 Chrome / Edge / Firefox 桌面版编写，使用了 CSS3 的变形、过渡、多列布局等特性，并按教材要求补齐私有前缀；页面统一使用 `<meta charset="UTF-8">`。

如提交前需要逐页验收，建议在 Chrome / Edge / Firefox 中打开 `index.html` 检查以下几项：古诗页竖排方向、信纸页横线与文字的对齐、风景页图像边框、导航条悬停的“进快出慢”过渡、表单的浏览器原生校验与 `range`/`output` 联动、电子杂志页三列与首字放大、清除浮动页第 1 个演示的父级塌陷效果。
