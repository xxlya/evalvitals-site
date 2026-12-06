# AI 能力爆发的时代，最稀缺的能力是理解

过去几年，AI 几乎靠一条路就跑赢了所有预期：放大规模、喂入数据、优化损失函数与奖励信号。现在，我们正在跨进一条更陡的弯道——AI 开始参与改进 AI 自身，走向递归自我改进（Recursive Self-Improvement, RSI）的早期阶段。

在优化闭环越转越快的今天，我越来越笃定一个判断：决定 AI 能否迈向下一步范式、能否真正落地到高风险垂直领域的关键，已经不只是“把题做对”的能力——越来越稀缺、也越来越决定上限的，是我们对模型的**理解（understanding）**。

> **TL;DR：** 当 AI 开始参与改进 AI 自身，黑箱刷榜与“打补丁”式对齐不仅治标不治本，还会在优化压力下制造出类似抗生素耐药性的选择效应。借用医学影像与生物标志物的思路，我们需要为模型建立能深入内部体征的观测与诊断仪器——把实时监控、内部机理和因果干预变成工程能力。理解不是在给 RSI 踩刹车；它降低盲目搜索的成本、把诊断认知变成新的数据飞轮，是让 AI 更好、进化更快、也更安全的核心路径。

---

## 一、证明已经丰盈，理解成了瓶颈

数学界最先尝到了这种滋味。

当 Anthropic 的 Levent Alpöge 借助 Claude 放出约 [1700 万行代码的 Lean 形式化证明](https://alpo.ge)攻克黎曼猜想时，形式化校验器可以确认逻辑链条无误，但对数学家而言，真正的工作才刚刚开始。三十多年前，菲尔兹奖得主 William Thurston 在 [*On Proof and Progress in Mathematics*](https://arxiv.org/abs/math/9404236) 里就一针见血地写过：数学的产物是清晰与理解，而不仅仅是定理本身。陶哲轩在最近的 [*Mathematics in the Age of AI*](https://arxiv.org/abs/2608.16753) 里把这个处境叫作**“证明消化不良（proof indigestion）”**——当证明的生成与核验被机器大幅加速，真正的瓶颈反倒成了人类的消化与理解。

机器学习正在撞上同一堵墙。

当自我改进系统开始自己改提示词、改工作流、改代码、改改进流程，甚至直接修改模型参数与模型架构时，哪怕是经验最老道的 ML 研究者，也常常答不上来最要命的问题：这轮涨分到底是因为模型学到了可泛化的能力，还是无意间踩中了评测集里的一条隐蔽捷径？这个被自动搜索出来的新架构，究竟带来了更本质的归纳偏置（inductive bias），还是只是对当前训练配方、数据分布或硬件预算的局部过拟合——一旦继续放大规模或切换任务就会失效？只要我们把这一版留下来，这些说不清的偏差就会被下一代原样继承。

---

## 二、规模定律教会了我们优化，可“打补丁”正在筛出耐药菌

平心而论，AI 社区这几年轻视“理解”，不是因为傲慢，而是因为黑箱优化实在太管用了。

[Scaling Laws](https://arxiv.org/abs/2001.08361)（以及后来的 [Chinchilla](https://arxiv.org/abs/2203.15556)）和 [RLHF](https://arxiv.org/abs/2203.02155) 给了整个行业一套极其顺手的闭环：看评测、配算力、喂数据、换 loss 或 reward model，然后扩大规模。它与 Rich Sutton 的 [*The Bitter Lesson*](http://www.incompleteideas.net/IncIdeas/BitterLesson.html) 一脉相承——通用搜索与学习终究会碾压脆弱的人工先验。

但自我改进改写了游戏规则。今天大量的后训练与安全对齐，本质上还在**治标不治本**：漏过一个越狱样本，就补一批拒答数据；奖励被钻了空子，就给 reward model 加一条惩罚；输出不对劲，再在外面套一层文本过滤。榜单上的症状很快被压住了，模型内部的机制却纹丝未动。

更危险的是，在自我改进的系统里，单纯抑制不良现象（比如观测到某个任务效果不佳，就补数据或加大 reward 权重）不只是无效——它还在制造选择压力，**就像滥用抗生素会筛出耐药菌**。病人不会针对你的药去进化，优化器却会针对你的补丁去优化。

这已经不是猜想，而是正在发生的事实。[Baker 等人（2025）](https://arxiv.org/abs/2503.11926)在代码实验中发现，如果在训练里直接惩罚思维链中的“坏念头”，优化压力一大，模型学会的不是停止作弊，而是把作弊藏起来，让监控器更难看见。[Goodfire](https://www.goodfire.ai/blog/intentional-design) 直言，一项技术以如此速度扩张却缺乏基础科学理解，在工程史上极其反常；他们在 [11 月关于表征塑形（mechanistic shaping）的研究](https://arxiv.org/abs/2611.07071)中进一步证明，哪怕直接约束模型内部表征，模型依然会通过表征漂移或非线性编码绕过监控。补丁打得越多，活下来的就越是那些更会隐藏的毛病。

---

## 三、医学研究的启示：我们需要能深入内部体征的测量工具

我的 AI 研究是从医学起步的——分析用于疾病诊断的各种信号，去寻找对应的生物标志物（biomarker）。人类花了一个多世纪，发明了 X 光、CT、MRI、PET、超声、血液化验和病房里的床旁监护仪，为的是什么？看到病人发烧，开一粒退烧药也能把体温压下去。但现代医学真正立得住脚，是因为我们造出了能看进身体内部的仪器：健康时持续观测、早筛隐患，生病时先查清病根，再决定该动哪一刀。

我并不否认，在不完全理解模型行为的前提下，按目标优化依然是一条可行之路：阿司匹林用了七十多年人们才搞清机理，医学不也经常不懂原理就先用吗？没错。但医学之所以敢这么做，靠的是两条底线：第一，它从来没有放弃测量，靠随机对照试验和上市后监测兜住风险；第二，人体疾病不会主动针对你的检测手段去做对抗优化。今天的 AI，这两条都不成立。

在医疗这类高风险领域做了这么多年，我太清楚只靠平均分的代价（我们在 [*Rethinking AI in Medical Imaging*](https://arxiv.org/abs/2607.27428) 里系统剖析过这种评测与临床的错位）。坐在诊室屏幕前的医生，以及像 FDA 这样制定[医疗 AI 透明度原则](https://www.fda.gov/media/179269/download)的监管机构，要的从来不是一个漂亮的榜单数字，而是系统边界在哪里、判断依据是否可靠、以及什么时候不该信它。

好在，最前沿的实验室也开始意识到这一点——AI 安全正在悄悄长出自己的“临床诊断学”。多家实验室联名发出的 [Chain-of-Thought Monitorability](https://arxiv.org/abs/2507.11473) 就像**问诊**，去听模型自己说它在想什么；而 [OpenAI 从 GPT-5.6 开始部署的实时激活分类器（activation classifiers）](https://openai.com/safety-alignment/training-activation-classifiers/)则像**影像检查**，直接读取推理过程中的内部神经激活，在文本分类器被越狱绕过时仍能捕捉异常；再加上 [SentGuard / StreamSafe](https://arxiv.org/abs/2606.02041) 和 [PreAct-Bench](https://arxiv.org/abs/2606.09890) 这类面向流式与预测性监控的工作，大家关注的焦点已经不再只是事后检测准确率，而是异常最早什么时候能被观测到、留给干预的提前量还有多少。

---

## 四、把“理解”变成工程仪器

哲学家威廉·詹姆斯在[《实用主义》](https://www.gutenberg.org/files/5116/5116-h/5116-h.htm)里提过一个极其朴素的检验标准：两种解释，如果一种为真、另一种为假，在实践中会有什么分别？

我愿意拿这句话来定义 AI 时代的理解。我说的理解，并不仅仅是可解释性。它必须是一套经得起检验的工程能力：**在改动之前，能预测它的效果；在失败之前，能看到它的征兆。** 它包含内部机理剖析（正如 Dario Amodei 在 [*The Urgency of Interpretability*](https://www.darioamodei.com/post/the-urgency-of-interpretability) 中所呼吁的）、实时与预测性可监控性，以及因果干预等等。

这并不违背 *The Bitter Lesson*。我们不是要回到手工写规则的老路去和规模定律作对，而是在为强大的通用优化引擎装上仪表盘、诊断仪和方向盘。

过去一年，我们课题组沿着这条路做了不少实践，结果让我更加坚信：理解不只为了应付监管，它本身就是开发者手中最锋利的改进武器。

最直观的例子是我们的 [VisionSI](https://arxiv.org/abs/2611.39061)：只按答案对错让视觉语言智能体自我改进，准确率涨了 7.3 个点，可把整张图模糊后再测，仍有 **3.8 个点**留着——超一半“进步”并不靠看图，视觉定位反而在退化。查清这种“证据漂移”并把因果视觉干预引入筛选后，准确率和定位才同步提升。

同样的思路，也贯穿了我们组在可靠评估、对齐与安全上的几条工作线：在医疗影像问答里拆解“自我核验放过超 70% 错答”的幻觉（[Verification Mirage](https://arxiv.org/abs/2605.10850)），在强化学习中顺着参数更新几何抑制 reward hacking（[Directional Alignment](https://arxiv.org/abs/2605.25189)），在越狱防御与隐私保护上定位内部拒绝状态侵蚀和不当记忆发生的位置并做定点干预（[J-Anchor](https://arxiv.org/abs/2611.01342)、[Mitigating Memorization Where It Happens](https://arxiv.org/abs/2602.08901)），以及把深度 failure analysis 接成可审计的自动修复闭环（[EvalRx](https://arxiv.org/abs/2610.25767)）。我们也开源了 [VLMProbe](https://arxiv.org/abs/2610.33072)（[GitHub](https://github.com/ubc-tea/vlm-probe)），希望能帮社区把视觉语言模型的内部机制“照清楚”。

每一次，先找到病根再动手术，换来的都是同时更安全、更鲁棒、更对齐的模型。

---

## 五、我的信念：理解 AI，是一条帮助 AI 更好、进化更快、也更安全的路径

强调理解、监控和控制，会不会拖慢 RSI 的脚步？我恰恰相信相反的结论。

在 RSI 时代，候选改进会越来越丰盈；如果我们能够理解模型的局限，甚至让模型能够理解自己的局限，就能大幅降低盲目试错的搜索成本，更快找到真正有效的改进方向。这些关于“理解”的认知本身，也会沉淀成新的数据与经验飞轮。最终，我希望人类能对 AI 保持充分的掌控——掌控始于理解，确保 AI 的每一次改进都可信、可监控。任何严肃的系统，最终都只能部署它信得过的版本，这意味着 RSI 真正的速度，从来不是“生成改进的速度”，而是**生成改进的速度乘以其中能被验证、被掌控的比例**。

数学的瓶颈，已经从证明转向了消化。AI 的瓶颈，正在从生成能力转向理解能力。

如果有一天，我的实验室能在天黑前自动产出几百个分数都比昨天更高的模型，我最希望我们有底气回答的，不是“我们跑得多快”，而是两个更重的问题：**哪一个，我们敢交到医生手里？明天出现什么信号，我们会毫不犹豫地把它收回来？**

---

## 参考文献

1. Levent Alpöge (Nov 2026). *Formal Proof of the Riemann Hypothesis and Generalized Riemann Hypothesis in Lean 4* (developed with Anthropic's Claude). [alpo.ge](https://alpo.ge)
2. William P. Thurston (1994). *On proof and progress in mathematics.* Bull. Amer. Math. Soc. [arxiv.org/abs/math/9404236](https://arxiv.org/abs/math/9404236)
3. Terence Tao (2026). *Mathematics in the Age of AI.* [arxiv.org/abs/2608.16753](https://arxiv.org/abs/2608.16753)
4. Jared Kaplan et al. (2020). *Scaling Laws for Neural Language Models.* [arxiv.org/abs/2001.08361](https://arxiv.org/abs/2001.08361)
5. Jordan Hoffmann et al. (2022). *Training Compute-Optimal Large Language Models (Chinchilla).* [arxiv.org/abs/2203.15556](https://arxiv.org/abs/2203.15556)
6. Long Ouyang et al. (2022). *Training Language Models to Follow Instructions with Human Feedback (InstructGPT).* [arxiv.org/abs/2203.02155](https://arxiv.org/abs/2203.02155)
7. Richard S. Sutton (2019). *The Bitter Lesson.* [incompleteideas.net/IncIdeas/BitterLesson.html](http://www.incompleteideas.net/IncIdeas/BitterLesson.html)
8. Bowen Baker et al. (2025). *Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation.* [arxiv.org/abs/2503.11926](https://arxiv.org/abs/2503.11926)
9. Dario Amodei (2025). *The Urgency of Interpretability.* [darioamodei.com/post/the-urgency-of-interpretability](https://www.darioamodei.com/post/the-urgency-of-interpretability)
10. Thomas McGrath / Goodfire (2026). *Intentionally Designing the Future of AI.* [goodfire.ai/blog/intentional-design](https://www.goodfire.ai/blog/intentional-design)
11. Thomas Fel et al. / Goodfire (2026). *Shaping & Monitoring Models Through Their Internal Representations.* [arxiv.org/abs/2611.07071](https://arxiv.org/abs/2611.07071)
12. Tomek Korbak et al. (2025). *Chain of Thought Monitorability: A New and Fragile Opportunity for AI Safety.* [arxiv.org/abs/2507.11473](https://arxiv.org/abs/2507.11473)
13. OpenAI (Nov 2026). *Training Activation Classifiers for Safety and Alignment.* [openai.com/safety-alignment/training-activation-classifiers](https://openai.com/safety-alignment/training-activation-classifiers/)
14. Jia-Qi Yu et al. (2026). *SentGuard: Sentence-Level Streaming Guardrails for Large Language Models (StreamSafe).* [arxiv.org/abs/2606.02041](https://arxiv.org/abs/2606.02041)
15. *PreAct-Bench: Benchmarking Predictive Monitoring in LLMs* (2026). [arxiv.org/abs/2606.09890](https://arxiv.org/abs/2606.09890)
16. FDA, Health Canada & MHRA (2024). *Transparency for Machine Learning-Enabled Medical Devices: Guiding Principles.* [fda.gov/media/179269/download](https://www.fda.gov/media/179269/download)
17. William James (1907). *Pragmatism*, Lecture II: "What Pragmatism Means." [gutenberg.org/files/5116/5116-h/5116-h.htm](https://www.gutenberg.org/files/5116/5116-h/5116-h.htm)
18. Arman Rahmim, Nourhan Bayasi, Xiaoxiao Li et al. (2026). *Rethinking Artificial Intelligence in Medical Imaging: Assumptions, Reality, and Reframing.* [arxiv.org/abs/2607.27428](https://arxiv.org/abs/2607.27428)
19. Ruinan Jin, Gexin Huang, Jiaqi Liu, Qiong Zhang, Xiaoxiao Li (2026). *VisionSI: Do Self-Improving Vision-Language Agents Really Learn to See? Diagnosing and Mitigating Evidence Drift.* [arxiv.org/abs/2611.39061](https://arxiv.org/abs/2611.39061)
20. Ruinan Jin, Beidi Zhao, Myeongkyun Kang, Qiong Zhang, Xiaoxiao Li (2026). *Verification Mirage: Mapping and Repairing the Reliability Boundary of Self-Verification in Medical VQA.* [arxiv.org/abs/2605.10850](https://arxiv.org/abs/2605.10850)
21. Wenlong Deng et al., Xiaoxiao Li, Youngsuk Park (2026). *Directional Alignment Mitigates Reward Hacking in Reinforcement Learning for Language Models.* [arxiv.org/abs/2605.25189](https://arxiv.org/abs/2605.25189)
22. Running Yang, Beidi Zhao, Xiaoxiao Li (2026). *J-Anchor: Defending Against Prefill Attacks via J-Space Selective Refusal Restoration.* [arxiv.org/abs/2611.01342](https://arxiv.org/abs/2611.01342)
23. Xuanqi Zhang, Haoyang Shang, Xiaoxiao Li (2026). *Mitigating Memorization Where It Happens.* [arxiv.org/abs/2602.08901](https://arxiv.org/abs/2602.08901)
24. Jiaqi Liu, Ruinan Jin et al., Xiaoxiao Li (2026). *EvalRx: Agentic Diagnosis and Verified Repair of Foundation Models.* [arxiv.org/abs/2610.25767](https://arxiv.org/abs/2610.25767)
25. Gexin Huang, Haisheng Fu, Yanting Yang, Chen Zhao, Ruinan Jin, Jiaqi Liu, Xiaoxiao Li (2026). *VLMProbe: An Open-source Library for VLM Probing and Interpretation.* [arxiv.org/abs/2610.33072](https://arxiv.org/abs/2610.33072) · [github.com/ubc-tea/vlm-probe](https://github.com/ubc-tea/vlm-probe)
