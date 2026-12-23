---
permalink: /
title: ""
excerpt: ""
author_profile: true
redirect_from: 
  - /about/
  - /about.html
---

<section class="profile-intro" id="about-me">
  {% include nau-logo.html %}
  <h1 class="intro-title"><span data-lang="en">Yiming Wang <span class="intro-name-secondary">王一鸣</span></span><span data-lang="zh">王一鸣 <span class="intro-name-secondary">Yiming Wang</span></span></h1>
  <p class="intro-role"><span data-lang="en">Faculty Member · School of Computer Science<br>Nanjing Audit University</span><span data-lang="zh">南京审计大学 · 计算机学院教师</span></p>
  <div class="research-tags" aria-label="Research interests / 研究方向">
    <span><span data-lang="en">Neural Video Coding</span><span data-lang="zh">神经视频编码</span></span>
    <span><span data-lang="en">Feature Coding for Machines</span><span data-lang="zh">面向机器的特征编码</span></span>
  </div>
</section>

<p class="bio-paragraph"><span data-lang="en">My research focuses on neural video coding (NVC) and feature coding for machines (FCM). I have published 30+ papers.</span><span data-lang="zh">我的研究方向为神经视频编码（NVC）和面向机器的特征编码（FCM），已发表学术论文 30 余篇。</span></p>

<p class="bio-paragraph"><span data-lang="en">I received my Ph.D. in <strong>Computer Science and Technology</strong> from the <strong>School of Computer Science and Software Engineering, Hohai University</strong> in 2025, supervised by <a href="https://cies.hhu.edu.cn/2024/0520/c21523a280042/page.htm">Prof. Bin Tang</a> and <a href="https://cies.hhu.edu.cn/2024/0521/c21522a280102/page.htm">Prof. Qian Huang</a>.</span><span data-lang="zh">我于 2025 年在<strong>河海大学计算机与软件学院</strong>获得<strong>计算机科学与技术博士学位</strong>，导师为 <a href="https://cies.hhu.edu.cn/2024/0520/c21523a280042/page.htm">唐斌教授</a>和<a href="https://cies.hhu.edu.cn/2024/0521/c21522a280102/page.htm">黄倩教授</a>。</span></p>

<p class="bio-paragraph"><span data-lang="en">In 2024, I was a research intern at the Multimedia Lab, ByteDance Inc., collaborating with <a href="https://scholar.google.com/citations?user=ffdIhlEAAAAJ&hl=en">Yaojun Wu</a> and <a href="https://scholar.google.com/citations?user=p_GmN9YAAAAJ&hl=en">Zhaobin Zhang</a> under the guidance of <a href="https://scholar.google.com/citations?user=5rhIVxQAAAAJ&hl=en">Kai Zhang</a> and <a href="https://scholar.google.com/citations?user=8G5-2OMAAAAJ&hl=en">Li Zhang</a>.</span><span data-lang="zh">2024 年，我在字节跳动多媒体实验室开展科研实习，在 <a href="https://scholar.google.com/citations?user=5rhIVxQAAAAJ&hl=en">张凯</a> 和 <a href="https://scholar.google.com/citations?user=8G5-2OMAAAAJ&hl=en">张莉</a> 的指导下，与 <a href="https://scholar.google.com/citations?user=ffdIhlEAAAAJ&hl=en">吴耀军</a>、<a href="https://scholar.google.com/citations?user=p_GmN9YAAAAJ&hl=en">张召宾</a> 合作开展研究。</span></p>

<div class="homepage-stats">
  <a class="scholar-citation-badge" href="https://scholar.google.com/citations?user=By3TYSwAAAAJ&hl=en&oi=ao" aria-label="Google Scholar citations / 谷歌学术引用">
    <i class="fas fa-graduation-cap" aria-hidden="true"></i>
    <span class="scholar-citation-badge__label"><span data-lang="en">Citations</span><span data-lang="zh">学术引用</span></span>
    <strong class="scholar-citation-badge__count" id="total_cit" aria-live="polite">{{ site.data.scholar.citedby | default: '—' }}</strong>
  </a>
  <div class="visit-stats" aria-live="polite" aria-atomic="true" data-uv="{{ site.data.visitors.uv }}" data-pv="{{ site.data.visitors.pv }}" data-updated="{{ site.data.visitors.updated }}">
    <span class="visit-metric">
      <span data-lang="en" title="Estimated unique visitors to this homepage. Updated every minute by Busuanzi.">Visitors</span><span data-lang="zh" title="不蒜子按浏览器标识估算的累计访客数，每分钟更新。">累计访客</span>
      {% assign uv = site.data.visitors.uv | append: '' %}
      {% if uv.size < 5 %}{% assign uv = uv | prepend: '00000' | slice: -5, 5 %}{% endif %}
      {% assign digits = uv | split: '' %}
      <strong id="homepage-visitors" class="visitor-counter" role="img" aria-label="{{ site.data.visitors.uv }}">{% for digit in digits %}<span>{{ digit }}</span>{% endfor %}</strong>
    </span>
    <span class="visit-metric">
      <span data-lang="en" title="Total homepage views, including repeat visits.">Page views</span><span data-lang="zh" title="主页累计浏览次数，包含重复访问。">浏览次数</span>
      <strong id="homepage-views">{{ site.data.visitors.pv }}</strong>
    </span>
    <small class="visit-status"><span data-lang="en">Last updated</span><span data-lang="zh">上次更新</span> <time datetime="{{ site.data.visitors.updated }}">{{ site.data.visitors.updated | date: "%Y-%m-%d %H:%M %z" }}</time></small>
  </div>
</div>

<h2 id="news">🔥 <span data-lang="en">News</span><span data-lang="zh">最新动态</span></h2>

- *2026.12*: &nbsp;🎉 <span data-lang="en">One paper accepted by Neural Networks.</span><span data-lang="zh">一篇论文被 Neural Networks 录用。</span>
- *2026.12*: &nbsp;🎉 <span data-lang="en">Two papers accepted by AAAI 2027.</span><span data-lang="zh">两篇论文被 AAAI 2027 录用。</span>
- *2026.12*: &nbsp;🎉 <span data-lang="en">One paper accepted by IEEE TCSVT.</span><span data-lang="zh">一篇论文被 IEEE TCSVT 录用。</span>
- *2026.11*: &nbsp;🎉 <span data-lang="en">One paper accepted by Pattern Recognition.</span><span data-lang="zh">一篇论文被 Pattern Recognition 录用。</span>
- *2026.10*: &nbsp;🎉 <span data-lang="en">One paper accepted by IEEE SPL.</span><span data-lang="zh">一篇论文被 IEEE SPL 录用。</span>
- *2026.09*: &nbsp;🎉 <span data-lang="en">Awarded funding under the Jiangsu Natural Science Foundation (Young Scientists Fund).</span><span data-lang="zh">江苏省自然科学基金（青年科学家基金）项目获批立项。</span>
- *2026.07*: &nbsp;🎉 <span data-lang="en">One paper accepted by ACM MM.</span><span data-lang="zh">一篇论文被 ACM MM 录用。</span>
- *2026.03*: &nbsp;🎉 <span data-lang="en">One paper accepted by ACM TOMM.</span><span data-lang="zh">一篇论文被 ACM TOMM 录用。</span>

<h2 id="publications">📝 <span data-lang="en">Publications</span><span data-lang="zh">学术论文</span></h2>

<p class="publication-note"><span data-lang="en"># Equal contribution. * Corresponding author.</span><span data-lang="zh"># 表示共同第一作者；* 表示通讯作者。</span></p>

<article class="paper-box publication-card" id="paper-nn-2026">
  <div class="paper-box-image"><div class="paper-thumbnail">
    <span class="badge">Neural Networks 2026</span>
    <img src="images/NN2026.jpg" alt="Restored portraits and their frequency spectra for DDPG, low-rank only, sparse only, and LRSD-DDPG" loading="lazy">
  </div></div>
  <div class="paper-box-text">
    <h3 class="paper-title"><span>Diffusion-Based</span> Image Restoration with <span>Low-Rank</span> and Sparse Constraints in Data Consistency</h3>
    <p class="paper-authors"><span>Zhangjing Yang</span>, <span>Rongjin Su</span>, <span>Tangchun Yang</span>, <strong>Yiming Wang<sup>*</sup></strong>, <span>Pu Huang</span>, <span>Fanlong Zhang</span></p>
    <div class="paper-venue-row">
      <span class="paper-venue">Neural Networks (NN 2026)</span>
    </div>
    {% include paper-actions.html key="yang2026diffusion" year="2026" pages="110062" doi="10.1016/j.neunet.2026.110062" %}
  </div>
</article>

<article class="paper-box publication-card" id="paper-pr-2026">
  <div class="paper-box-image"><div class="paper-thumbnail">
    <span class="badge">Pattern Recognition 2026</span>
    <img src="images/PR2026.png" alt="Uncertainty-aware visual coding framework for robust embodied perception" loading="lazy">
  </div></div>
  <div class="paper-box-text">
    <h3 class="paper-title">Uncertainty-Aware Visual Coding for Robust Embodied Perception of Unmanned Systems</h3>
    <p class="paper-authors"><strong>Yiming Wang</strong>, Hao Lu, Xin Li, Xing Li, Qian Huang<sup>*</sup></p>
    <div class="paper-venue-row">
      <span class="paper-venue">Pattern Recognition (PR 2026)</span>
    </div>
    {% include paper-actions.html key="wang2026uncertainty" year="2026" pages="115296" %}
  </div>
</article>

<article class="paper-box publication-card" id="paper-spl-2026">
  <div class="paper-box-image"><div class="paper-thumbnail">
    <span class="badge">IEEE SPL 2026</span>
    <img src="images/SPL2026.png" alt="PSFNet network architecture" loading="lazy">
  </div></div>
  <div class="paper-box-text">
    <h3 class="paper-title">Patch-wise and Spatial-Frequency Collaborative Network for Lightweight Image Super-Resolution</h3>
    <p class="paper-authors">Zhongna Ying<sup>#</sup>, <strong>Yiming Wang<sup>#</sup></strong>, Yanfang Wang<sup>*</sup>, Qian Huang<sup>*</sup></p>
    <div class="paper-venue-row">
      <span class="paper-venue">IEEE Signal Processing Letters (SPL 2026)</span>
    </div>
    {% include paper-actions.html key="ying2026patchwise" year="2026" code="https://github.com/isymwang/PSFNet" %}
  </div>
</article>

<article class="paper-box publication-card">
  <div class="paper-box-image"><div class="paper-thumbnail">
    <span class="badge">ACM MM 2026</span>
    <img src="images/MM2026.png" alt="DSC-SPFC overview" loading="lazy">
  </div></div>
  <div class="paper-box-text">
    <h3 class="paper-title">DSC-SPFC: End-to-End Structure-Preserving Feature Coding with Dual-Stream Companding</h3>
    <p class="paper-authors">Qian Huang, Zhimu Shi, <strong>Yiming Wang*</strong>, Xing Li, Xin Li, Haoxuan Xiong, Zaipeng Xie, Qing Meng, Pengcheng Zhang</p>
    <div class="paper-venue-row">
      <span class="paper-venue">ACM International Conference on Multimedia (ACM MM 2026)</span>
    </div>
    {% include paper-actions.html key="huang2026dscspfc" year="2026" type="inproceedings" pages="3434--3443" %}
  </div>
</article>

<article class="paper-box publication-card">
  <div class="paper-box-image"><div class="paper-thumbnail">
    <span class="badge">ACM TOMM 2026</span>
    <img src="images/TOMM2026.png" alt="Dual-scale transformer overview" loading="lazy">
  </div></div>
  <div class="paper-box-text">
    <h3 class="paper-title">Dual-Scale Transformer with Variable Bitrate Synchronization for Neural Video Compression</h3>
    <p class="paper-authors"><strong>Yiming Wang</strong>, Yaojun Wu, Zhaobin Zhang, Qian Huang*, Bin Tang, Zhangjing Yang, Kai Zhang, Li Zhang</p>
    <div class="paper-venue-row">
      <span class="paper-venue">ACM Transactions on Multimedia Computing, Communications, and Applications (ACM TOMM 2026)</span>
    </div>
    {% include paper-actions.html key="wang2026dualscale" year="2026" volume="22" number="5" pages="139:1--139:24" doi="10.1145/3801159" %}
  </div>
</article>

<article class="paper-box publication-card" id="paper-icme-2025">
  <div class="paper-box-image"><div class="paper-thumbnail">
    <span class="badge">ICME 2025</span>
    <img src="images/ICME2025.png" alt="JPEG AI transcoding overview" loading="lazy">
  </div></div>
  <div class="paper-box-text">
    <h3 class="paper-title">Efficient Local-Global Collaboration Transcoding for JPEG AI</h3>
    <p class="paper-authors"><strong>Yiming Wang</strong>, Zhaobin Zhang, Yaojun Wu, Qian Huang*, Bin Tang, Kai Zhang, Li Zhang</p>
    <div class="paper-venue-row">
      <span class="paper-venue">IEEE International Conference on Multimedia &amp; Expo (ICME 2025)</span>
      <span class="paper-award"><span data-lang="en">Best Paper Finalist (Top 15 Best Paper)</span><span data-lang="zh">最佳论文入围（Top 15 Best Paper）</span></span>
    </div>
    {% include paper-actions.html key="wang2025efficient" year="2025" type="inproceedings" pages="1--6" doi="10.1109/ICME59968.2025.11208970" %}
  </div>
</article>

<article class="paper-box publication-card">
  <div class="paper-box-image"><div class="paper-thumbnail">
    <span class="badge">Knowledge-Based Systems 2025</span>
    <img src="images/KBS2025.png" alt="Multiscale learned video compression overview" loading="lazy">
  </div></div>
  <div class="paper-box-text">
    <h3 class="paper-title">Multiscale Motion-Aware and Spatial-Temporal-Channel Contextual Coding Network for Learned Video Compression</h3>
    <p class="paper-authors"><strong>Yiming Wang</strong>, Qian Huang*, Bin Tang, Xin Li, Xing Li</p>
    <div class="paper-venue-row">
      <span class="paper-venue">Knowledge-Based Systems (KBS 2025)</span>
    </div>
    {% include paper-actions.html key="wang2025multiscale" year="2025" volume="316" pages="113401" doi="10.1016/j.knosys.2025.113401" %}
  </div>
</article>

<h3><span data-lang="en">Other Publications</span><span data-lang="zh">其他论文</span></h3>


<article class="publication-compact">
  <div class="paper-box-text">
    <h3 class="paper-title">STFE-VC: Spatio-Temporal Feature Enhancement for Learned Video Compression</h3>
    <p class="paper-authors"><strong>Yiming Wang</strong>, Qian Huang*, Bin Tang, Xin Li, Xing Li</p>
    <div class="paper-venue-row">
      <span class="paper-venue">Expert Systems with Applications (ESWA 2025)</span>
    </div>
    {% include paper-actions.html key="wang2025stfevc" year="2025" volume="272" pages="126682" doi="10.1016/j.eswa.2025.126682" %}
  </div>
</article>
<article class="publication-compact">
  <div class="paper-box-text">
    <h3 class="paper-title">Temporal Context Video Compression with Flow-Guided Feature Prediction</h3>
    <p class="paper-authors"><strong>Yiming Wang</strong>, Qian Huang*, Bin Tang, Huashan Sun, Xiaotong Guo, and Zhuang Miao</p>
    <div class="paper-venue-row">
      <span class="paper-venue">Expert Systems with Applications (ESWA 2024)</span>
    </div>
    {% include paper-actions.html key="wang2024temporal" year="2024" volume="247" pages="123322" doi="10.1016/j.eswa.2024.123322" %}
  </div>
</article>
<article class="publication-compact">
  <div class="paper-box-text">
    <h3 class="paper-title">Video Stabilization: A Comprehensive Survey</h3>
    <p class="paper-authors"><strong>Yiming Wang</strong>, Qian Huang*, Chuanxu Jiang, Jiwen Liu, Mingzhou Shang, and Zhuang Miao*</p>
    <div class="paper-venue-row">
      <span class="paper-venue">Neurocomputing, 2023</span>
    </div>
    {% include paper-actions.html key="wang2023stabilization" year="2023" volume="516" pages="205--230" doi="10.1016/j.neucom.2022.10.008" %}
  </div>
</article>
<article class="publication-compact">
  <div class="paper-box-text">
    <h3 class="paper-title">Learned Video Compression with Spatial-Temporal Optimization</h3>
    <p class="paper-authors"><strong>Yiming Wang</strong>, Qian Huang*, Bin Tang, Wenting Liu, Wenchao Shan, Qian Xu</p>
    <div class="paper-venue-row">
      <span class="paper-venue">IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2024)</span>
    </div>
    {% include paper-actions.html key="wang2024optimization" year="2024" type="inproceedings" pages="3715--3719" doi="10.1109/ICASSP48485.2024.10446198" %}
  </div>
</article>
<article class="publication-compact">
  <div class="paper-box-text">
    <h3 class="paper-title">FGC-VC: Flow-Guided Context Video Compression</h3>
    <p class="paper-authors"><strong>Yiming Wang</strong>, Qian Huang*, Bin Tang, Huashan Sun, and Xiaotong Guo</p>
    <div class="paper-venue-row">
      <span class="paper-venue">IEEE International Conference on Image Processing (ICIP 2023)</span>
    </div>
    {% include paper-actions.html key="wang2023fgcvc" year="2023" type="inproceedings" pages="3175--3179" doi="10.1109/ICIP49359.2023.10222501" %}
  </div>
</article>
<article class="publication-compact">
  <div class="paper-box-text">
    <h3 class="paper-title">Neural Video Compression with In-Loop Contextual Filtering and Out-of-Loop Reconstruction Enhancement</h3>
    <p class="paper-authors">Yaojun Wu, Chaoyi Lin, <strong>Yiming Wang</strong>, Semih Esenlik, Zhaobin Zhang, Kai Zhang, Li Zhang*</p>
    <div class="paper-venue-row">
      <span class="paper-venue">ACM International Conference on Multimedia (ACM MM 2025)</span>
    </div>
    {% include paper-actions.html key="wu2025neural" year="2025" type="inproceedings" pages="12016--12024" doi="10.1145/3746027.3755059" %}
  </div>
</article>
<article class="publication-compact" id="paper-eswa-2026">
  <div class="paper-box-text">
    <h3 class="paper-title">Structural Enhanced Robust Discriminative Least Squares Regression for Image Classification</h3>
    <p class="paper-authors">Zhangjing Yang, Jiacheng Miao, Pu Huang, <strong>Yiming Wang<sup>*</sup></strong>, Fanlong Zhang</p>
    <div class="paper-venue-row">
      <span class="paper-venue">Expert Systems with Applications (ESWA 2026)</span>
    </div>
    {% include paper-actions.html key="yang2026structural" year="2026" volume="305" pages="130841" doi="10.1016/j.eswa.2025.130841" %}
  </div>
</article>
<article class="publication-compact">
  <div class="paper-box-text">
    <h3 class="paper-title">Dual-Domain Feature Modulation for Lightweight Image Super-Resolution</h3>
    <p class="paper-authors">Qian Huang, Yuying Liu, <strong>Yiming Wang*</strong>, Qing Yu, Hai Tan</p>
    <div class="paper-venue-row">
      <span class="paper-venue">IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2026)</span>
    </div>
    {% include paper-actions.html key="huang2026dual" year="2026" type="inproceedings" pages="10592--10596" doi="10.1109/ICASSP55912.2026.11461376" %}
  </div>
</article>
<article class="publication-compact">
  <div class="paper-box-text">
    <h3 class="paper-title">Learned Video Compression with Refined Adaptive Flow Pyramid and Coordinate-Aware Attention</h3>
    <p class="paper-authors">Qian Huang, Wenting Liu, Xin Li, <strong>Yiming Wang*</strong></p>
    <div class="paper-venue-row">
      <span class="paper-venue">IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2025)</span>
    </div>
    {% include paper-actions.html key="huang2025pyramid" year="2025" type="inproceedings" pages="1--5" doi="10.1109/ICASSP49660.2025.10888905" %}
  </div>
</article>
<article class="publication-compact">
  <div class="paper-box-text">
    <h3 class="paper-title">Learned Video Compression with Spatial Correlation Priors and Hierarchical Temporal Attention</h3>
    <p class="paper-authors">Qian Huang, Wenchao Shan, Qian Xu, Zaipeng Xie, <strong>Yiming Wang*</strong></p>
    <div class="paper-venue-row">
      <span class="paper-venue">IEEE International Conference on Image Processing (ICIP 2025)</span>
    </div>
    {% include paper-actions.html key="huang2025priors" year="2025" type="inproceedings" pages="1468--1473" doi="10.1109/ICIP55913.2025.11084689" %}
  </div>
</article>
<article class="publication-compact">
  <div class="paper-box-text">
    <h3 class="paper-title">Neighbor-Aware Feature-Driven Motion Compensation for Learned Video Compression</h3>
    <p class="paper-authors">Hao Lu, Qian Huang<sup>*</sup>, Ziyang Yin, Zaipeng Xie, <strong>Yiming Wang</strong></p>
    <div class="paper-venue-row">
      <span class="paper-venue">IEEE International Conference on Image Processing (ICIP 2025)</span>
    </div>
    {% include paper-actions.html key="lu2025neighbor" year="2025" type="inproceedings" pages="731--736" doi="10.1109/ICIP55913.2025.11084507" %}
  </div>
</article>
<article class="publication-compact" id="paper-tcsvt-2026">
  <div class="paper-box-text">
    <h3 class="paper-title">Robust Fidelity Guidance for Diffusion-Based Image Restoration with Non-Gaussian Noise</h3>
    <p class="paper-authors">Zhangjing Yang, Tangchun Yang, Rongjin Su, <strong>Yiming Wang</strong>, Pu Huang, Yuhui Zheng</p>
    <div class="paper-venue-row">
      <span class="paper-venue">IEEE Transactions on Circuits and Systems for Video Technology (TCSVT 2026)</span>
    </div>
    {% include paper-actions.html key="yang2026robust" year="2026" doi="10.1109/TCSVT.2026.3758428" %}
  </div>
</article>


<section class="projects-section" aria-labelledby="projects">
  <h2 id="projects">🚀 <span data-lang="en">Projects</span><span data-lang="zh">科研项目</span></h2>
  <ul>
    <li><span data-lang="en">Jiangsu Natural Science Foundation (Young Scientists Fund)</span><span data-lang="zh">江苏省自然科学基金（青年科学家基金）</span></li>
    <li><span data-lang="en">Fundamental Research Funds for the Central Universities</span><span data-lang="zh">中央高校基本科研业务费专项资金</span></li>
    <li><span data-lang="en">Jiangsu Postgraduate Research Innovation Program (2017, 2023)</span><span data-lang="zh">江苏省研究生科研创新项目（2017，2023）</span></li>
  </ul>
</section>

<h2 id="honors">🎖 <span data-lang="en">Honors and Awards</span><span data-lang="zh">荣誉与奖励</span></h2>

- *2026*, <span data-lang="en">Third Prize, Science and Technology Award of the Jiangsu Association for International Science and Technology Promotion (1/9).</span><span data-lang="zh">江苏省对外科学技术促进会科学技术奖三等奖（排名 1/9）。</span>
- *2025*, <span data-lang="en">Best Paper Finalist (Top 15 Best Paper), IEEE International Conference on Multimedia &amp; Expo (ICME).</span><span data-lang="zh">IEEE 国际多媒体与博览会（ICME）最佳论文入围（Top 15 Best Paper）。</span>
- *2025*, <span data-lang="en">IEEE International Conference on Image Processing (ICIP) Travel Grant (US$1,000).</span><span data-lang="zh">IEEE 国际图像处理大会（ICIP）差旅资助（1,000 美元）。</span>
- *2024*, <span data-lang="en">Outstanding Student of Jiangsu Province.</span><span data-lang="zh">江苏省三好学生。</span>
- *2023*, <span data-lang="en">National Scholarship for Doctoral Students.</span><span data-lang="zh">博士研究生国家奖学金。</span>
- *2022*, <span data-lang="en">First Prize, Science and Technology Award of the Jiangsu Information Technology Application Society (3/5).</span><span data-lang="zh">江苏省信息技术应用学会科学技术奖一等奖（排名 3/5）。</span>
- *2019*, <span data-lang="en">Jiangsu Software Scholarship (one of 42 recipients province-wide).</span><span data-lang="zh">江苏省软件奖学金（全省 42 名获奖者之一）。</span>
- *2018*, <span data-lang="en">National Scholarship for Master's Students.</span><span data-lang="zh">硕士研究生国家奖学金。</span>

<h2 id="service">🤝 <span data-lang="en">Academic Service</span><span data-lang="zh">学术服务</span></h2>

<h3><span data-lang="en">Professional Society Service</span><span data-lang="zh">学会任职</span></h3>

- <span data-lang="en">Member, Technical Committee on Multimedia, China Society of Image and Graphics (CSIG).</span><span data-lang="zh">中国图象图形学学会（CSIG）多媒体专业委员会委员。</span>
- <span data-lang="en">Executive Committee Member, Technical Committee on Multimedia Technology, China Computer Federation (CCF).</span><span data-lang="zh">中国计算机学会（CCF）多媒体技术专业委员会执行委员。</span>

<h3><span data-lang="en">Conference Program Committees</span><span data-lang="zh">会议程序委员会</span></h3>

- AAAI Conference on Artificial Intelligence (AAAI): 2026.
- ACM International Conference on Multimedia (ACM MM): 2025–2026.
- IEEE International Conference on Multimedia and Expo (ICME): 2024–2026.
- IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP): 2024–2026.

<h3><span data-lang="en">Journal Reviewing</span><span data-lang="zh">期刊审稿</span></h3>

- IEEE Transactions on Multimedia (TMM)
- IEEE Transactions on Circuits and Systems for Video Technology (TCSVT)
- IEEE Transactions on Broadcasting (TBC)
- ACM Transactions on Multimedia Computing, Communications, and Applications (TOMM)
- Pattern Recognition (PR)
- Neural Networks (NN)
- Knowledge-Based Systems (KBS)
- Expert Systems with Applications (ESWA)
- Neurocomputing

<h2 id="education">📖 <span data-lang="en">Education</span><span data-lang="zh">教育经历</span></h2>

- *2021.09 – 2025.06*, <span data-lang="en">Ph.D. in Computer Science and Technology, Hohai University, Nanjing, China.</span><span data-lang="zh">河海大学，计算机科学与技术博士，中国南京。</span>
- *2016.09 – 2019.06*, <span data-lang="en">M.S. in Software Engineering, Hohai University, Nanjing, China.</span><span data-lang="zh">河海大学，软件工程硕士，中国南京。</span>
- *2012.09 – 2016.06*, <span data-lang="en">B.S. in Software Engineering, Jiangsu Ocean University, Lianyungang, China.</span><span data-lang="zh">江苏海洋大学，软件工程学士，中国连云港。</span>

<h2 id="mentoring">👨‍🎓 <span data-lang="en">Student Mentoring</span><span data-lang="zh">学生培养</span></h2>

<p><span data-lang="en">In collaboration with research teams at Hohai University and Nanjing Audit University, I co-mentor undergraduate and graduate students working on learned image and video compression and feature coding for machines. Every student I have co-mentored has published at least one paper in a CCF-recommended conference or journal. In every cohort, at least one master's student has received the National Scholarship for Master's Students.</span><span data-lang="zh">我与河海大学、南京审计大学的研究团队合作，协助指导本科生和研究生，研究方向涵盖学习式图像与视频压缩、面向机器的特征编码。我协助指导的每位学生均已在 CCF 推荐的会议或期刊发表至少一篇论文；每届至少一名硕士研究生获得国家奖学金。</span></p>

<p><span data-lang="en">Our graduates have joined </span><span data-lang="zh">毕业生就业去向包括：</span><span class="company-inline"><span class="company-inline__logo"><img src="images/company-logos/huawei.svg" alt="Huawei logo"></span><span data-lang="en">Huawei</span><span data-lang="zh">华为</span></span><span data-lang="en">, </span><span data-lang="zh">、</span><span class="company-inline"><span class="company-inline__logo"><img src="images/company-logos/bytedance-blue.svg" alt="ByteDance logo"></span><span data-lang="en">ByteDance</span><span data-lang="zh">字节跳动</span></span><span data-lang="en">, </span><span data-lang="zh">、</span><span class="company-inline"><span class="company-inline__logo"><img src="images/company-logos/pinduoduo-red.png" alt="Pinduoduo logo"></span><span data-lang="en">Pinduoduo</span><span data-lang="zh">拼多多</span></span><span data-lang="en">, </span><span data-lang="zh">、</span><span class="company-inline"><span class="company-inline__logo"><img src="images/company-logos/vivo.svg" alt="vivo logo"></span>vivo</span><span data-lang="en">, </span><span data-lang="zh">、</span><span class="company-inline"><span class="company-inline__logo"><img src="images/company-logos/meituan.svg" alt="Meituan logo"></span><span data-lang="en">Meituan</span><span data-lang="zh">美团</span></span><span data-lang="en">, </span><span data-lang="zh">、</span><span class="company-inline"><span class="company-inline__logo company-inline__logo--zyt"><img src="images/company-logos/zyt.png" alt="ZYT logo"></span>ZYT</span><span data-lang="en">, </span><span data-lang="zh">、</span><span class="company-inline"><span class="company-inline__logo"><img src="images/company-logos/nari.png" alt="NARI Group logo"></span><span data-lang="en">NARI Group</span><span data-lang="zh">南瑞集团</span></span><span data-lang="en">, </span><span data-lang="zh">、</span><span class="company-inline"><span class="company-inline__logo company-inline__monogram company-inline__monogram--telecom">CT</span><span data-lang="en">Tianyi Security (China Telecom)</span><span data-lang="zh">天翼安全（中国电信）</span></span><span data-lang="en">, </span><span data-lang="zh">、</span><span class="company-inline"><span class="company-inline__logo"><img src="images/company-logos/saic.png" alt="SAIC Motor logo"></span><span data-lang="en">SAIC Motor</span><span data-lang="zh">上汽集团</span></span><span data-lang="en">, </span><span data-lang="zh">、</span><span class="company-inline"><span class="company-inline__logo company-inline__monogram company-inline__monogram--cmb">CMB</span><span data-lang="en">China Merchants Bank Nanjing Branch</span><span data-lang="zh">招商银行南京分行</span></span><span data-lang="en">, and </span><span data-lang="zh">、</span><span class="company-inline"><span class="company-inline__logo company-inline__monogram company-inline__monogram--boc">BOC</span><span data-lang="en">Bank of China Software Center</span><span data-lang="zh">中国银行软件中心</span></span><span data-lang="en">.</span><span data-lang="zh">。</span></p>

<p><span data-lang="en">Students interested in multimedia compression and machine-oriented visual coding are welcome to contact me.</span><span data-lang="zh">欢迎对多媒体压缩和面向机器的视觉编码感兴趣的同学与我联系。</span></p>

<section class="internship-section" aria-labelledby="internships">
  <h2 id="internships"><span data-lang="en">Internships</span><span data-lang="zh">实习经历</span></h2>
  <div class="internship-row">
    <div class="internship-period"><span data-lang="en"><time datetime="2024-07">07. 2024</time> – <time datetime="2024-12">12. 2024</time></span><span data-lang="zh"><time datetime="2024-07">2024.07</time> – <time datetime="2024-12">2024.12</time></span></div>
    <div class="internship-detail">
      <img class="internship-logo" src="images/company-logos/bytedance-blue.svg" alt="ByteDance" width="26" height="26">
      <div class="internship-copy">
        <p class="internship-title"><span data-lang="en">ByteDance Multimedia Lab, Research Intern</span><span data-lang="zh">字节跳动多媒体实验室 · 科研实习生</span></p>
        <p class="internship-location"><span data-lang="en">Beijing, China</span><span data-lang="zh">中国 · 北京</span></p>
      </div>
    </div>
  </div>
</section>

{% include travel-map.html %}
