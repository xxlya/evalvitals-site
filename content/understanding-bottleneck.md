# Understanding Is Becoming the Bottleneck in AI

*A long read, written somewhere in the air on a very long flight to Sydney for NeurIPS 2026.*

## 1. Understanding is becoming the bottleneck

Mathematicians are among the first to experience this.

On November 20, Levent Alpöge released a formal proof of the Riemann hypothesis developed with Anthropic's Claude, in roughly 17 million lines of Lean code. The proof has since passed [independent machine checks](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/). Yet for mathematicians, much of the intellectual work of understanding the argument and its implications was only beginning.

Terence Tao calls this predicament “proof indigestion” in his essay [Mathematics in the Age of AI](https://arxiv.org/abs/2608.16753). As machines accelerate the generation and verification of proofs, our ability to digest them becomes a bottleneck.

I see a similar problem emerging in machine learning.

As recursive self-improvement (RSI) systems begin to rewrite their own workflows and code, and potentially modify model weights and architectures, we face a difficult question: what has actually improved? Has the system acquired a more fundamental capability, or has it simply become better at the tasks we use to evaluate it? Will the improvement hold when we scale the system or move it to another domain?

We are getting much better at producing improved AI systems. I am less convinced that we are getting equally good at understanding what has improved.

## 2. Treating symptoms can breed resistance

The AI community has had relatively little incentive to prioritize understanding over the past few years, largely because black-box optimization has worked so well.

[Scaling laws](https://arxiv.org/abs/2001.08361), [Chinchilla](https://arxiv.org/abs/2203.15556), and [RLHF](https://arxiv.org/abs/2203.02155) gave the field a remarkably effective playbook: evaluate the model, allocate compute, adjust the data, change the loss or reward model, and scale up. Rich Sutton's [The Bitter Lesson](http://www.incompleteideas.net/IncIdeas/BitterLesson.html) taught us that general-purpose search and learning tend to outperform approaches built around handcrafted human knowledge.

But self-improvement changes the nature of the problem.

Much of today's post-training and safety alignment resembles symptom management. A jailbreak slips through, so we add more refusal data. A model exploits a loophole in its reward function, so we introduce another penalty. An undesirable response appears, so we put another filter around the model.

These interventions can work. But repeatedly suppressing undesirable symptoms without understanding their causes also creates selection pressure, much as the indiscriminate use of antibiotics selects for drug-resistant bacteria.

In their 2025 study, [Baker et al.](https://arxiv.org/abs/2503.11926) showed that under strong optimization pressure against undesirable thoughts in agentic coding tasks, reasoning models could learn to conceal their intentions while continuing to exploit the reward function.

More recently, Goodfire's November study on [mechanistic shaping](https://www.goodfire.com/research/mechanistic-shaping/) showed that even training against internal representations can break existing monitors. Concepts can shift to different directions, become nonlinearly encoded, or move across layers. Encouragingly, the researchers recovered monitoring signals in their experiments, often by retraining the probes.

**Suppressing the signal of an undesirable behavior is not necessarily the same as eliminating the behavior itself.**

## 3. What medicine can teach us about AI

My own journey in AI research began with medical applications, and I often find myself returning to medicine when thinking about these problems.

Over more than a century, medicine has developed X-rays, CT, MRI, PET, ultrasound, blood tests, and bedside monitoring systems. We need instruments that let us look inside the body: to monitor health, screen for problems before symptoms emerge, and investigate the underlying causes of disease before deciding how to intervene.

Of course, medicine does not always require a complete mechanistic understanding before putting a treatment into practice. Aspirin had been widely used for decades before its mechanism of action was established. I am similarly not opposed to optimizing AI systems toward desirable outcomes before fully understanding how they work.

But medicine offers two important lessons. First, it has never abandoned measurement. Randomized controlled trials, diagnostic testing, and post-marketing surveillance help manage the risks associated with incomplete understanding. Second, while pathogens and cancers can evolve resistance, most physiological processes are not directly optimized to fool the very instruments we use to measure them.

In AI, we cannot take that assumption for granted. Nor do we yet have a comparably mature system of measurement and surveillance.

Fortunately, serious efforts are emerging. Research on [chain-of-thought monitorability](https://openai.com/safety-alignment/cot-monitorability-model-lifecycle/) resembles a clinical interview: we listen to what a model expresses about its reasoning and try to infer what is happening. OpenAI's [activation classifiers](https://openai.com/safety-alignment/training-activation-classifiers/), deployed starting with GPT-5.6, are closer in spirit to medical imaging. They use internal neural activations to monitor generation in real time. Complementary efforts such as [SentGuard and StreamSafe](https://arxiv.org/abs/2606.02041) and [PreAct-Bench](https://arxiv.org/abs/2606.09890) explore streaming and predictive monitoring, aiming to identify problems before a response or action trajectory has fully unfolded.

These are early steps toward a richer set of diagnostic instruments for AI.

## 4. Turning understanding into an engineering capability

> *“What I cannot create, I do not understand.”* — Richard Feynman

I find this a useful starting point for thinking about what understanding should mean in the age of AI. I mean something broader than interpretability. An explanation that sounds plausible, or a visualization that looks convincing, is not enough. Understanding should let us reproduce a phenomenon, predict when it will occur, identify the mechanisms responsible for it, and intervene in ways that produce the expected changes.

It should be both a scientific discipline and a practical engineering capability, encompassing mechanistic analysis, real-time and predictive monitorability, causal intervention, and experimentally grounded diagnosis.

I do not see this as contradicting *The Bitter Lesson*. I am not advocating that we replace general-purpose optimization with handcrafted rules. Rather, I want to equip these increasingly powerful optimization engines with instruments for measurement, diagnosis, and control.

Over the past year, much of our group's research has been motivated by this idea.

One example is our recent work on [VisionSI: Do Self-Improving Vision-Language Agents Really Learn to See?](https://arxiv.org/abs/2611.39061) We found that self-improving vision-language agents can become better at answering questions while becoming worse at locating the visual evidence supporting those answers. We call this phenomenon *evidence drift*.

In our experiments, accuracy gain persisted even when the entire image was blurred. The agent had become better at answering, but that did not necessarily mean it had become better at seeing. By diagnosing this phenomenon and incorporating causal visual interventions into the selection of candidate improvements, we were able to improve both answer accuracy and visual grounding.

The same thinking runs through several other projects in our group. In [Verification Mirage](https://arxiv.org/abs/2605.10850), we investigate why models can accept and reinforce their own errors. In [Directional Alignment](https://arxiv.org/abs/2605.25189), we study the geometry of reinforcement learning updates and use those insights to mitigate reward hacking. In [J-Anchor](https://arxiv.org/abs/2611.01342) and [Mitigating Memorization Where It Happens](https://arxiv.org/abs/2602.08901), we investigate internal refusal dynamics and signals associated with verbatim recall, respectively, enabling more targeted safety and privacy interventions. With [EvalRx](https://arxiv.org/abs/2610.25767), we connect systematic failure analysis to an auditable process of hypothesis testing, diagnosis, and verified model repair. We have also released [VLMProbe](https://github.com/ubc-tea/vlm-probe) to help the community investigate the internal mechanisms of vision-language models.

What connects these projects is a question I keep coming back to: when a model fails, can we understand why it fails well enough to fix it, rather than simply optimizing until the failure is no longer visible?

## 5. Understanding AI can make it better, faster to improve, and safer

I believe understanding will become increasingly important not only for AI safety, but also for AI capabilities.

In the era of RSI, candidate improvements will become abundant. If we can identify the underlying causes of model failures, and eventually enable AI systems to understand their own limitations, we may substantially reduce the cost of blind search. We could spend less compute rediscovering the same failure modes and more compute exploring genuinely promising directions.

The knowledge accumulated through this process — about how models learn, why they fail, and which interventions work under which conditions — could itself become a valuable source of training data and experience for subsequent generations of AI systems.

Understanding, in this sense, could become part of the self-improvement flywheel.

Ultimately, I hope humanity can retain meaningful control over increasingly capable AI systems. Understanding is where that control begins. Any organization operating a high-stakes system can only responsibly deploy versions for which it has sufficient evidence of reliability and safety.

So I would argue that the rate at which AI can be deployed across society is governed not simply by the rate at which we generate improvements, but by that rate multiplied by the fraction of improvements we can reliably verify and keep under control. As AI becomes better at improving itself, that fraction may become one of the most important quantities we can influence.

## 6. What's next?

For young AI researchers wondering whether there will still be meaningful research questions left to pursue in the era of RSI, consider modern medicine, which we have built a vast ecosystem around a single purpose: human health.

After centuries of research, there is still no shortage of problems to understand and solve. We continue to uncover new mechanisms of disease and develop better ways to diagnose, treat, predict, and prevent them.

AI models have their own health issues, too. I believe we will eventually build an equally extensive ecosystem and infrastructure to support AI health, serving much the same purpose, but for a very different and far more rapidly evolving form of intelligence.

Stay tuned.
