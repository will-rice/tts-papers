---
identifier: arxiv:2612.01594v1
title: Can a Voice Change Its Medium? A 0.1%-Parameter Bridge Between Frozen Speech Giants
authors:
  - Shengjie Chen
  - Bohan Li
published: "2026-12-01T11:40:11+00:00"
url: https://arxiv.org/abs/2612.01594v1
source: arxiv
doi: null
arxiv_id: 2612.01594v1
categories:
  - cs.SD
  - eess.AS
---

# Can a Voice Change Its Medium? A 0.1%-Parameter Bridge Between Frozen Speech Giants

Shengjie Chen^(\*) Bohan Li Independent Researcher National University
of Singapore chensj2020@gmail.com bohanli1227@gmail.com
^(\*)Corresponding author Repository:
[https://www.modelscope.cn/models/OrientLuna/OrTTS-Qwen3-LFM-0.6B](https://www.modelscope.cn/models/OrientLuna/OrTTS-Qwen3-LFM-0.6B)

Preprint. November 2026

###### Abstract

Modern neural speech systems bind a strong generator to its jointly
trained acoustic decoder. We ask whether a strictly frozen speech
generator can instead drive an independently pretrained, frozen neural
acoustic decoder through a tiny learned interface, without retraining
either endpoint. We show that a compact feedforward temporal bridge—no
attention, diffusion, or recurrence, and at most one frame (80 ms) of
lookahead—suffices to map free-running generative trajectories across
heterogeneous frame rates and coding manifolds, using only $`\sim`$0.1%
(down to 0.007%) of the combined endpoint parameters. (1) Low-cost
stitching. Across eight pairings of six generators and three frozen
decoders spanning FSQ-iSTFT, RVQ, and Mel-iSTFT paradigms, sub-0.2%
bridges let a frozen generator inherit an external decoder’s strengths,
e.g., LiquidCodec’s $`17.7\times`$ faster CPU decoding for Qwen3-TTS at
$`<2\%`$ bridge overhead, or Vocos’s fidelity for Audio8-TTS. (2) What
makes stitching work. Deeply fused source taps and warm-start adaptation
enable near-native intelligibility, whereas early semantic–speaker
decoupling and coarse multi-frame latent patches break it. A controlled
Qwen3-TTS$`\rightarrow`$LiquidCodec study shows why the bridge can be so
small: single-frame maps already explain most target variance, the
correspondence is frame-local, and 5 h of data trained for about six
minutes on one GPU nearly matches the full 25 h pool. (3) Downstream
deployment. Removing the decoding bottleneck enables generator-side
co-optimization that reaches $`6.1\times`$–$`7.4\times`$ speedups on
ARM64 CPUs. These results suggest a modular, mix-and-match path for
speech and omni-modal foundation models.

Keywords: model stitching; frozen pretrained speech models; tiny learned
bridge; parameter-efficient adaptation; low-data training; neural audio
codecs; text-to-speech; on-device inference.

## 1 Introduction

The _Platonic Representation Hypothesis_ (PRH; Huh et al. \[7\])
proposes that as deep networks scale across architectures and
modalities, their internal representations converge toward a shared
statistical geometry. _Plato’s Key_ (Cheng et al. \[8\]) pushes this
observation from geometry to function: across 12 frozen text LLMs, a
closed-form orthogonal rotation and single global scale suffices to
inject factual key states across independent backbones without gradient
updates (41% median transfer accuracy). Yet while foundation models in
speech have proliferated across autoregressive, flow-matching, and codec
architectures—each offering distinct strengths in multilingual prosody,
speaker cloning, or lightweight waveform synthesis \[17, 13, 16, 15, 2,
20\]—their generators and decoders remain tightly coupled in fixed
generator–decoder pairs. Instead of retraining monolithic stacks for
every hardware or quality target, can an ultra-narrow learned interface
compose the complementary strengths of two frozen speech giants?

Answering this question requires moving beyond static embeddings and
recorded waveforms. Prior codec translators such as BridgeCodec \[4\]
translate deterministic _analysis latents_ extracted from real audio. In
free-running text-to-speech, by contrast, a generator has no
ground-truth acoustic reference and rolls forward through its own latent
trajectory. We hypothesize that once such a trajectory passes sufficient
semantic–acoustic depth, its free-running states preserve an intrinsic,
temporally local cross-medium correspondence. Under this view, a narrow
feedforward bridge can seamlessly transfer a frozen generator’s output
onto an external frozen decoder whenever local acoustic structure is
exposed—and should fail sharply whenever endpoints isolate speaker
conditioning or over-compress time into coarse patches.

#### Scope of the study.

In our primary cross-medium stitching study (§§3–5), both pretrained
endpoints stay strictly frozen and only the temporal bridge is learned
across locked free-running trajectories from six generators and three
decoders (§4). In an accompanying engineering deployment study on
Qwen3-TTS-0.6B$`\rightarrow`$LiquidCodec (§6), we keep the target
decoder and all 16 inter-frame codebook interfaces intact while applying
practical generator-side acceleration (4-bit QAT, predictor
distillation, and quantized-code bridge fine-tuning).

#### Contributions.

1.  1.  Ultra-narrow cross-medium stitching across frozen speech models (§3,
        §5.1). We introduce a strictly frozen generator–decoder composition
        framework bridged by a compact local interface ($`\leq`$1-frame
    lookahead) spanning 0.007%–0.16% of combined endpoint parameters
    ($`\geq`$99.84% frozen). Across eight tested pairings of six
    generators and three frozen decoders spanning three decoding
    paradigms, paired renderings preserve near-native intelligibility at
    minimal adaptation cost, letting frozen generators directly inherit
    external decoder properties—from LiquidCodec’s $`17.7\times`$ CPU
        speedup on Qwen3-TTS ($`<2\%`$ bridge overhead) to Vocos’s waveform
        fidelity on Audio8-TTS.
2.  2.  Structural determinants of cross-medium stitchability: enablers,
        failure limits, and local alignment (§5.2–5.3). Evaluating
        heterogeneous generator taps under a unified 15-sentence English
        benchmark characterizes both positive and negative drivers of narrow
        bridging: deep semantic–acoustic fusion taps (cutting WER up to
        $`10\times`$) and warm-start incremental adaptation enable transfer,
        whereas early speaker-decoupled representations (Spark), coarse VAE
        patches (VoxCPM2), small-pool scratch overfitting, and ASR–fidelity
        mismatches define sharp limits. A controlled mechanistic case study
        on Qwen3-TTS$`\rightarrow`$LiquidCodec further shows why bridging
        can be compact: even single-frame maps capture most target variance,
        matched causal and lookahead ablations confirm tight frame-local
        synchronization (reaching 87.5% pure-AR $`R^{2}`$ under
        full-schedule training), and 1–5 h of data suffices for fast
        convergence.
3.  3.  Practical on-device deployment optimization and outlook (§6). Once
        narrow-bridge stitching removes the decoding bottleneck on
        Qwen3-TTS + LiquidCodec, we conduct a practical edge-deployment case
        study combining 4-bit backbone QAT, 3-layer distillation, and
        4-group geometric residual folding ($`1/2/4/8`$) without altering
        the 16-codebook cross-frame interface. On two 4-thread ARM64 CPUs
        without accelerators, this co-optimized pipeline reaches
        $`6.1\times`$–$`7.4\times`$ end-to-end speedups (RTF
        $`\approx 0.31`$) with clearly isolated timbre–quality trade-offs,
        illustrating a general “stitch-then-optimize” pathway for future
        model families and accelerators.

## 2 Related work

#### Model stitching and representation compatibility.

The Platonic Representation Hypothesis \[7\] posits statistical
convergence across independently trained networks and modalities, while
Plato’s Key \[8\] shows that closed-form orthogonal rotation plus global
scaling already enables functional state transfer across frozen text
LLMs. Related model-stitching studies connect frozen network layers
through a restricted trainable interface to test functional equivalence
in vision and language \[5, 6, 24\], where Mai et al. \[24\] show that
compatibility hinges on stitch depth, adapter design, and downstream
supervision. Whereas these benchmarks inspect static or observed-input
states, autoregressive and flow-matching speech generation evolves
trajectories without ground-truth acoustic frames; our study tests when
such free-running generative latents remain locally alignable across
heterogeneous acoustic media.

#### Speech codec interfaces and decoder replacement.

Neural codecs and vocoders expose incompatible interfaces spanning
discrete RVQ tokens, continuous Mel spectrograms, and grouped FSQ
coordinates \[1, 3, 2, 20\]. To bridge codecs directly,
BridgeCodec \[4\] uses a Schrödinger bridge with a Mamba-enhanced U-Net
to translate waveform-encoded latents from an 8 kHz encoder to a 48 kHz
decoder on recorded speech at a matched 25 Hz latent grid. Meanwhile,
LFM2.5-Audio retains Mimi’s tokenizer while training a faster
detokenizer tailored to its fixed tokens \[25, 20\]. Both lines operate
either on recorded-audio analysis latents or within a single fixed
tokenizer vocabulary; neither tests whether an ultra-compact interface
can map free-running speech trajectories across disparate frame rates
and coding paradigms into an independently pretrained, frozen decoder,
nor quantifies the minimal parameter, lookahead, and training-data
budgets required.

#### Reducing intra-frame acoustic-token generation.

Prior autoregressive codec systems \[9, 14\] and acceleration schemes
for multi-codebook generation include delayed codebook patterns
(MusicGen \[10\]), masked parallel decoding (SoundStorm \[11\]), and RVQ
position-aware speculative decoding for Qwen3-TTS \[26\] (whose speedup
varies with draft acceptance rate). As an on-device extension downstream
of cross-medium stitching, our deployment study deterministically folds
the 15 residual steps into four geometric groups
($`\lceil\log_{2}(15+1)\rceil=4`$) while keeping the 16-codebook
inter-frame interface invariant.

## 3 Stitching frozen speech components

Addressing Contribution 1, this section formalizes how an ultra-narrow
learned bridge couples two strictly frozen speech endpoints across
heterogeneous frame rates and latent manifolds.

### 3.1 Problem setting and reusable components

We seek to render speech from a frozen pretrained speech generator $`G`$
through an independently pretrained, frozen neural acoustic decoder
$`\mathcal{D}_{\mathrm{tgt}}`$. Let $`G`$ take text $`x`$ and, where
supported, a speaker prompt $`r`$, producing computation record
$`\tau=G(x,r;\xi)`$ under sampling randomness $`\xi`$. This record
contains the native acoustic output sequence
$`\mathbf{z}_{1:T_{\mathrm{src}}}`$ and the tapped source feature
sequence
$`\phi^{(l)}(\tau)\in\mathbb{R}^{T_{\mathrm{src}}\times d_{\mathrm{src}}}`$
at cut $`l`$. Because source and target frame rates may differ
($`f_{\mathrm{src}}`$ vs. $`f_{\mathrm{tgt}}`$), a deterministic
rate-alignment operator
$`\mathcal{R}_{f_{\mathrm{src}}\to f_{\mathrm{tgt}}}`$ maps source
features onto the $`T`$-frame target grid ($`\mathcal{R}=\mathrm{Id}`$
when $`f_{\mathrm{src}}=f_{\mathrm{tgt}}`$):

```math
\tilde{\mathbf{z}}_{1:T}=\mathcal{R}_{f_{\mathrm{src}}\to f_{\mathrm{tgt}}}\!\left(\phi^{(l)}(\tau)\right). \tag{1}
```

The lightweight temporal bridge $`\mathcal{B}_{\theta}`$ translates
these aligned states into the target latent manifold, after which a
parameter-free fixed interface operator $`\mathcal{I}_{\mathrm{tgt}}`$
formats them for $`\mathcal{D}_{\mathrm{tgt}}`$, yielding the stitched
waveform

```math
\widehat{W}=\mathcal{D}_{\mathrm{tgt}}\!\left(\mathcal{I}_{\mathrm{tgt}}\!\left(\mathcal{B}_{\theta}(\tilde{\mathbf{z}}_{1:T})\right)\right)=\mathcal{D}_{\mathrm{tgt}}\!\left(\mathcal{I}_{\mathrm{tgt}}\!\left(\mathcal{B}_{\theta}\!\left(\mathcal{R}_{f_{\mathrm{src}}\to f_{\mathrm{tgt}}}(\phi^{(l)}(\tau))\right)\right)\right). \tag{2}
```

During main stitching training, $`G`$, $`\phi^{(l)}`$, $`\mathcal{R}`$,
$`\mathcal{I}_{\mathrm{tgt}}`$, and $`\mathcal{D}_{\mathrm{tgt}}`$
remain strictly frozen; only the bridge weights $`\theta`$ are
optimized. Table 1 contrasts this frozen-endpoint regime with our
separate deployment study (§6).

| Component                                              | Frozen stitching study (§5) | Deployment adaptation (§6)             |
| ------------------------------------------------------ | --------------------------- | -------------------------------------- |
| Source backbone                                        | Frozen                      | Q4_0 QAT tuning, then frozen           |
| Residual predictor                                     | Frozen as part of source    | 3-layer distillation (S15/G4)          |
| Embedding tables & output heads (16)                   | Frozen                      | Frozen                                 |
| Temporal bridge $`\mathcal{B}_{\theta}`$               | Trained (65k–1.48M params)  | Fine-tuned on quantized discrete codes |
| Target acoustic decoder $`\mathcal{D}_{\mathrm{tgt}}`$ | Frozen                      | Frozen                                 |

Table 1: Trainable components in the frozen stitching and deployment
adaptation studies. Main stitching (§5) freezes both endpoints and
trains only $`\mathcal{B}_{\theta}`$. Deployment (§6) additionally
adapts the backbone, predictor, and bridge for quantized CPU execution
while keeping embedding tables, output heads, and
$`\mathcal{D}_{\mathrm{tgt}}`$ frozen.

![](arxiv-2612-01594v1--8ca7bdaabfe4.figures/figure-1.webp)

Figure 1: Stitching pretrained speech components through a minimal
learned interface. (a) A feedforward temporal bridge translates a
selected source representation to a frozen target decoder while both
endpoints remain frozen. (b) Each locked source trajectory yields three
paired outputs: native $`W_{\!A}`$, stitched $`W_{\!B}`$, and target
round-trip reference $`W_{\!C}`$ (§4.1). (c) Source taps across shallow,
intermediate, and pre-head stages govern cross-medium accessibility.

### 3.2 Temporal alignment and interface anatomy

On our rate-matched flagship pairing
Qwen3-TTS-0.6B$`\rightarrow`$LiquidCodec (12.5 Hz $`\to`$ 12.5 Hz),
$`\mathcal{R}=\mathrm{Id}`$ and $`T=T_{\mathrm{src}}`$. The source tap
reads the 512-dimensional dequantized sum
$`\tilde{\mathbf{z}}_{t}=\sum_{j=0}^{15}e_{j}(c_{t,j})\in\mathbb{R}^{512}`$
of the 16 predicted RVQ embeddings. We standardize
$`\tilde{\mathbf{z}}_{t}`$ using training-set statistics
$`\mathbf{u}_{t}=(\tilde{\mathbf{z}}_{t}-\bm{\mu}_{z})\oslash\bm{\sigma}_{z}\in\mathbb{R}^{512}`$,
append one trailing zero-padded sentinel frame ($`t=T+1`$) for causal
flush, and concatenate a 2-bit validity/EOF flag
$`\mathbf{f}_{t}\in\{0,1\}^{2}`$ (with $`\mathbf{f}_{1:T}=(0,1)`$ and
$`\mathbf{f}_{T+1}=(1,0)`$).

The standard 1.48M-parameter (1,476,656 params) bridge is a pure
feedforward ConvNet without attention or recurrence, combining two
parallel pathways: a local skip/short-window branch
$`\mathbf{h}_{t}^{\mathrm{loc}}\in\mathbb{R}^{512}`$ to preserve
frame-local acoustic detail, and a 6-layer causal dilated
depthwise-separable ConvNet $`\mathbf{x}^{(m)}\in\mathbb{R}^{256}`$
($`m=1,\dots,6`$) fed by $`[\mathbf{u},\mathbf{f}]\in\mathbb{R}^{514}`$
via
$`\mathbf{x}^{(0)}=\sigma(\mathrm{Conv}_{1\times 1}([\mathbf{u},\mathbf{f}]))`$
to aggregate multi-scale coarticulatory context:

```math
\displaystyle\mathbf{h}_{t}^{\mathrm{loc}} \displaystyle=\mathbf{W}_{r}\mathbf{u}_{t}+\mathbf{W}_{u}\,\sigma\!\left(\mathrm{Conv1d}_{k=3}^{\mathrm{left}}(\mathbf{u})_{t}\right),
```

```math
\displaystyle\mathbf{x}^{(m)} \displaystyle=\mathbf{x}^{(m-1)}+\sigma\!\left(\mathrm{PW}_{m}\!\left(\sigma\!\left(\mathrm{DW}_{k=3,d_{m}}^{\mathrm{left}}(\mathbf{x}^{(m-1)})\right)\right)\right), \tag{3}
```

where $`\sigma`$ is SiLU, the local convolution ($`k=3`$,
$`512\to 256`$) feeds $`\mathbf{W}_{u}\in\mathbb{R}^{512\times 256}`$
alongside the framewise skip matrix
$`\mathbf{W}_{r}\in\mathbb{R}^{512\times 512}`$, and dilations
$`d_{m}\in\{1,2,4,8,16,32\}`$ yield a
$`1+\sum_{m=1}^{6}2d_{m}=127`$-frame one-sided receptive field. Source
inspection confirms that every $`k=3`$ convolution uses _strict
left-only zero padding_ $`(2d_{m},0)`$ (and $`(2,0)`$ in the local
branch), so index $`s`$ depends only on $`\{s-126,\ldots,s\}`$.
Evaluating the merged features at offset index
$`s=t+\Delta\in\{2,\ldots,T+1\}`$ with $`\Delta=+1`$ (80 ms lookahead at
12.5 Hz; the sentinel absorbs $`t=T`$) therefore covers an exact window
of $`\{t-125,\ldots,t,t+1\}`$ (127 frames total) without peeking at
$`t+2`$ or beyond.

Given merged features
$`\mathbf{h}^{\mathrm{loc}}_{t+\Delta}+\mathbf{W}_{e}\mathbf{x}^{(6)}_{t+\Delta}`$
(where $`\mathbf{W}_{e}\in\mathbb{R}^{512\times 256}`$ expands channels
back to 512), a bounded projection
$`\mathbf{W}_{o}\in\mathbb{R}^{48\times 512}`$ maps states into 48
continuous coordinates of LiquidCodec’s $`12\times 4`$ grouped FSQ
domain ($`[8,7,6,6]`$ levels per group):

```math
\displaystyle\hat{\mathbf{q}}_{t} \displaystyle=\mathbf{m}+\mathbf{h}\odot\tanh\!\left[\mathbf{W}_{o}\!\left(\mathbf{h}^{\mathrm{loc}}_{t+\Delta}+\mathbf{W}_{e}\mathbf{x}^{(6)}_{t+\Delta}\right)+\mathbf{b}_{o}\right],
```

```math
\displaystyle\mathbf{b}_{o} \displaystyle=\operatorname{atanh}\!\left[\operatorname{clip}\!\left((\bm{\mu}_{q}-\mathbf{m})\oslash\mathbf{h},\,-0.99,\,0.99\right)\right], \tag{4}
```

where $`\mathbf{m}=(\mathbf{lo}+\mathbf{hi})/2`$ and
$`\mathbf{h}=(\mathbf{hi}-\mathbf{lo})/2`$ bound valid FSQ ranges. In
the source implementation, $`\mathbf{W}_{r}`$ uses orthogonal
initialization, the local convolution uses Kaiming uniform
initialization, $`(\mathbf{W}_{u},\mathbf{W}_{e},\mathbf{W}_{o})`$ use
Xavier uniform initialization with $`\mathrm{gain}=0.01`$, and
$`\mathbf{b}_{o}`$ aligns the initial output to the empirical target
mean $`\bm{\mu}_{q}`$. Notice that $`\hat{\mathbf{q}}_{t}`$ enters
LiquidCodec’s frozen $`\mathcal{D}_{\mathrm{tgt}}`$ (from*quantizer via
fixed
$`\mathcal{I}*{\mathrm{tgt}}(\hat{\mathbf{q}})=\texttt{project_out}(\hat{\mathbf{q}})`$)
directly as continuous float32 FSQ coordinates *without discrete
rounding or STE*, ensuring smooth end-to-end gradient flow into
$`\theta`$ during training and zero extra quantization loss at
inference. Target interfaces for Mimi (512-dim normalized
decode_latent), Vocos (interpolated 100-bin log-Mel), and scaled
65K/194K/513K bridges follow the exact same frozen-decoder contract and
are summarized in Appendix A.

### 3.3 Training objective and supervision

For the flagship Qwen3-TTS$`\rightarrow`$LiquidCodec pairing,
supervision uses target coordinates
$`\mathbf{q}_{1:T}=\mathcal{E}_{\mathrm{tgt}}(W_{\!A})`$ extracted from
native source waveform $`W_{\!A}`$ and the corresponding target-codec
round-trip waveform
$`W_{\!C}=\mathcal{D}_{\mathrm{tgt}}(\mathcal{I}_{\mathrm{tgt}}(\mathbf{q}_{1:T}))`$.
Full waveform–coordinate training minimizes

```math
\mathcal{L}_{\mathrm{bridge}}=\underbrace{\mathcal{L}_{\mathrm{MR\text{-}STFT}}(\widehat{W},W_{\!C})+0.05\,\mathcal{L}_{\mathrm{L1}}(\widehat{W},W_{\!C})}_{\mathcal{L}_{\mathrm{wave}}(\widehat{W},W_{\!C})}+\lambda_{\mathrm{coord}}\,\frac{1}{T}\sum_{t=1}^{T}\mathcal{L}_{\mathrm{Huber}}\!\left(\frac{\hat{\mathbf{q}}_{t}-\mathbf{q}_{t}}{\mathbf{s}_{\mathrm{FSQ}}}\right), \tag{5}
```

where
$`\widehat{W}=\mathcal{D}_{\mathrm{tgt}}(\mathcal{I}_{\mathrm{tgt}}(\hat{\mathbf{q}}_{1:T}))`$,
$`\mathcal{L}_{\mathrm{MR\text{-}STFT}}`$ sums spectral convergence and
log-magnitude L1 across three resolutions
($`n_{\mathrm{fft}}\in\{256,512,1024\}`$,
$`\mathrm{hop}=n_{\mathrm{fft}}/4`$), $`\mathcal{L}_{\mathrm{L1}}`$ is
target-RMS normalized waveform L1, and $`\mathcal{L}_{\mathrm{Huber}}`$
($`\delta=1.0`$) is normalized by
$`\mathbf{s}_{\mathrm{FSQ}}=0.25\times`$ the FSQ quantization interval.
On full waveform–coordinate runs, $`\lambda_{\mathrm{coord}}`$ is
calibrated once at initialization so median coordinate gradient norm
equals $`0.2\times`$ median waveform gradient norm
($`\lambda_{\mathrm{coord}}=19.20`$ in standard configuration), while
lightweight architecture and data-scaling ablations (§5.3) optimize the
coordinate Huber term directly under matched schedules (Appendix A). The
full training pool comprises 19,842 streams (1,127,568 frames; 25.06 h;
35 voices): 19,095 waveform re-encoded trajectories and 747 free-running
native AR trajectories (Appendix A). Data-scaling experiments (§5.3)
evaluate 1 h (549 streams), 5 h (2,882 streams), and 25 h under the
identical 100k-clip schedule.

## 4 Experimental design

### 4.1 Model coverage and locked-trajectory protocol

Our main stitching matrix spans six open-source speech
generators—Qwen3-TTS-0.6B \[17\] (12.5 Hz, 16-codebook RVQ AR),
Audio8-TTS \[28\] (21.5 Hz, 10-codebook RVQ AR), CosyVoice-300M \[13\]
(25 Hz and 50 Hz semantic-token + flow), ZipVoice-Distill \[16\]
(93.75 Hz continuous Mel flow), VoxCPM2 \[29\] (6.25 Hz continuous VAE
latent patches), and Spark-TTS-0.5B \[15\] (50 Hz decoupled
BiCodec)—evaluated across eight source–decoder pairings targeting three
frozen neural acoustic decoders spanning the main decoding paradigms:
LiquidCodec \[20\] (12.5 Hz, $`12\times 4`$ FSQ-iSTFT, 36.4M decoder),
Mimi \[3\] (12.5 Hz, 8-codebook RVQ), and Vocos \[2\] (93.75 Hz 100-band
Mel-iSTFT).

To eliminate sampling variance across decoding paths, every request
locks one computation record $`\tau`$ (sharing the exact linguistic and
prosodic plan) and renders three paired waveforms:

```math
W_{\!A}=\mathcal{D}_{\mathrm{src}}(\mathbf{z}_{1:T_{\mathrm{src}}}),\qquad W_{\!B}=\mathcal{D}_{\mathrm{tgt}}\!\left(\mathcal{I}_{\mathrm{tgt}}\!\left(\mathcal{B}_{\theta}(\mathcal{R}_{f_{\mathrm{src}}\to f_{\mathrm{tgt}}}(\phi^{(l)}(\tau)))\right)\right),\qquad W_{\!C}=\mathcal{D}_{\mathrm{tgt}}\!\left(\mathcal{E}_{\mathrm{tgt}}(W_{\!A})\right). \tag{6}
```

Here $`W_{\!A}`$ is the source model’s native waveform, $`W_{\!B}`$ is
the stitched output from Eq. (2), and $`W_{\!C}`$ is the official
target-codec round-trip reference applied to $`W_{\!A}`$, isolating the
target medium’s ideal reconstruction ceiling on that exact utterance.

### 4.2 Evaluation suites, denominators, and objective judges

Cross-decoder comparisons (Table 2) use $`N=40`$ paired multilingual
requests spanning 10 unique texts $`\times`$ 4 speakers (680 total
evaluation units: 568 normalized English words across 32 EN requests, 60
Chinese characters across 4 ZH requests, and 52 mixed tokens across 4
MIX requests). Source-interface probes (Table 3) evaluate _all six_
non-Qwen configurations under a unified zero-exposure 15-sentence
English benchmark (300 Whisper-normalized words / 298 raw words,
verified 0-overlap against our 568-utterance training and cross-model
probe prompt pool, anchored to clean female prompt en_female_01).
Frame-level ablations (Table 4) evaluate 168 held-out clips (16,805
frames; 0.37 h; 20 voices), explicitly separating the 144 re-encoded
clips (15,561 frames) from the 24 pure-autoregressive clips (1,244
frames: 12 3-layer S15 + 12 5-layer P5 residual-predictor runs).

Intelligibility uses Whisper-large-v3 \[21\] (EN WER and language-routed
MIX MER) and Paraformer-zh \[22\] (ZH CER). Speaker matching uses
Seed-TTS-Eval WavLM-SV \[12, 23\]: SIM-nat compares against $`W_{\!A}`$,
while SIM-ref compares against the prompt audio. Acoustic quality
reports 16 kHz speech-mode ViSQOL \[27\] (using $`W_{\!A}`$ as reference
in Stage I, and _same-codes_ official Qwen 12.5 Hz (12Hz) decodes in
Stage II via resample*poly, Appendix A), UTMOS \[19\], and Meta Audiobox
Aesthetics \[18\] PQ/CE. Variance explained is defined as
$`R^{2}=1-\sum(\hat{\mathbf{q}}-\mathbf{q})^{2}/\sum(\mathbf{q}-\bar{\mathbf{q}}*{\mathrm{train}})^{2}`$
evaluated uniformly over held-out frames, where
$`\bar{\mathbf{q}}\_{\mathrm{train}}`$ is the training-set target mean.

## 5 Evidence for pretrained speech model stitching

### 5.1 Feasible pairings and quality–efficiency operating points

|                                                                    |                 |        |        |         |         |         |        |
| ------------------------------------------------------------------ | --------------- | ------ | ------ | ------- | ------- | ------- | ------ |
| Generator & output path                                            | Total err (680) | EN WER | ZH CER | MIX MER | SIM-ref | SIM-nat | ViSQOL |
| Qwen-Base native (12.5 Hz)                                         | 1.03% (7/680)   | 1.06%  | 0.0%   | 1.92%   | 0.5409  | 1.0000  | –      |
| Qwen$`\rightarrow`$LiquidCodec (1.48M)                             | 1.18% (8/680)   | 0.88%  | 0.0%   | 5.77%   | 0.3783  | 0.6734  | 2.290  |
|    Qwen native$`\rightarrow`$LiquidCodec RT                        | 0.74% (5/680)   | 0.70%  | 0.0%   | 1.92%   | 0.5032  | 0.8803  | 3.291  |
| Qwen$`\rightarrow`$Mimi (1.71M)                                    | 1.32% (9/680)   | 0.88%  | 0.0%   | 7.69%   | 0.3208  | 0.5446  | 1.706  |
|    Qwen native$`\rightarrow`$Mimi RT                               | 0.88% (6/680)   | 0.70%  | 0.0%   | 3.85%   | 0.4576  | 0.7694  | 2.369  |
| Qwen$`\rightarrow`$Vocos (0.47M)                                   | 1.62% (11/680)  | 0.88%  | 0.0%   | 11.54%  | 0.3000  | 0.4296  | 1.569  |
|    Qwen native$`\rightarrow`$real Mel$`\rightarrow`$Vocos RT       | 0.74% (5/680)   | 0.70%  | 0.0%   | 1.92%   | 0.5304  | 0.9503  | 4.416  |
| Audio8-TTS native (44.1 kHz)                                       | 1.18% (8/680)   | 0.88%  | 0.0%   | 5.77%   | 0.4068  | 1.0000  | –      |
| Audio8-TTS$`\rightarrow`$LiquidCodec (adapted)                     | 4.26% (29/680)  | 3.35%  | 5.0%   | 13.46%  | 0.3681  | 0.5719  | 1.519  |
|    Audio8-TTS native$`\rightarrow`$LiquidCodec RT                  | 1.32% (9/680)   | 1.06%  | 0.0%   | 5.77%   | 0.4291  | 0.8656  | 3.534  |
| Audio8-TTS$`\rightarrow`$Vocos (temporal)                          | 1.32% (9/680)   | 0.88%  | 0.0%   | 7.69%   | 0.4165  | 0.7694  | 3.008  |
|    Audio8-TTS native$`\rightarrow`$real Mel$`\rightarrow`$Vocos RT | 1.47% (10/680)  | 0.88%  | 0.0%   | 9.62%   | 0.4211  | 0.9401  | 4.436  |

Table 2: Paired cross-decoder comparisons on 40 multilingual requests
(10 unique texts $`\times`$ 4 speakers = 680 units: 568 EN + 60 ZH + 52
MIX). RT denotes target-codec round-trip reference $`W_{\!C}`$; SIM-nat
compares to $`W_{\!A}`$.

![](arxiv-2612-01594v1--8ca7bdaabfe4.figures/figure-2.webp)

Figure 2: Intelligibility and fidelity across source–target pairings.
(a) Qwen3-TTS-0.6B paired with LiquidCodec, Mimi, and Vocos (40
multilingual requests). (b) Audio8-TTS paired with LiquidCodec and Vocos
(40 requests). (c) ZipVoice-Distill paired with LiquidCodec across 3
unseen speakers (6 EN, 108 words) to isolate cross-speaker
generalization (13.89% $`\rightarrow`$4.63% WER); see Table 3 for
ZipVoice on the unified 15 EN (300-word) benchmark. Open diamonds
indicate target round-trip references $`W_{\!C}`$.

Table 2 and Fig. 2 address Contribution 1 across all six source–target
pairs. For Qwen3-TTS$`\rightarrow`$LiquidCodec, a compact
1.48M-parameter bridge preserves near-native intelligibility (1.18%
aggregate error vs. 1.03% native; 0.0% Mandarin CER) alongside moderate
speaker transfer (SIM-nat 0.673, ViSQOL 2.290). By swapping out Qwen’s
native ConvNet decoder without retraining either endpoint, the stitched
path inherits LiquidCodec’s $`17.70\times`$ net 4-thread CPU decoding
speedup (Table 7, 4,844 ms to 274 ms per 10 s audio), with the streaming
bridge ($`\Delta=+1`$, 80 ms lookahead) itself adding under 2% (5.45 ms)
of decoder-path latency.

Across target codecs, ASR intelligibility decouples sharply from
acoustic fidelity: Qwen$`\rightarrow`$Vocos retains low English WER
(0.88%) yet drops to low perceptual fidelity (ViSQOL 1.569, SIM-nat
0.430) despite Vocos’s high round-trip score, and mixed-language MER
increases across every stitched target. Conversely, on Audio8-TTS the
target ranking flips—Vocos clearly outperforms adapted LiquidCodec
(ViSQOL 3.01 vs. 1.52)—showing that round-trip quality alone cannot
predict cross-manifold compatibility.

### 5.2 Source interface accessibility under unified 15 EN evaluation

| Source ($`f_{\mathrm{src}}`$) | Bridge params | Native / RT WER | Setting A              | Setting B              | Setting C            | SIM-nat (A / B / C)   | ViSQOL (A / B / C) |
| ----------------------------- | ------------- | --------------- | ---------------------- | ---------------------- | -------------------- | --------------------- | ------------------ |
| Audio8-TTS (21.5 Hz)          | 154k (0.15M)  | 1.33% / 1.33%   | 54.00% (code sum)      | 14.00% (post-history)  | 5.33% (subframes)    | 0.128 / 0.388 / 0.385 | 1.76 / 2.17 / 2.00 |
| CosyVoice-300M (25 Hz)        | 157k (0.16M)  | 4.33% / 3.67%   | 92.67% (pre-flow)      | 41.00% (post-flow Mel) | 30.00% (gen-adapted) | 0.072 / 0.359 / 0.431 | 1.34 / 2.10 / 1.80 |
| CosyVoice-300M (50 Hz)        | 157k (0.16M)  | 3.00% / 3.33%   | 43.67% (pre-flow)      | 29.33% (post-flow Mel) | –                    | 0.068 / 0.309         | 1.33 / 1.95        |
| ZipVoice-Distill (93.75 Hz)   | 334k (0.33M)  | 2.00% / 2.00%   | 3.67% (zero-shot)      | 1.33% (incremental)    | 2.00% (scratch)      | 0.457 / 0.616 / 0.488 | 2.50 / 2.48 / 1.20 |
| VoxCPM2 (continuous VAE)      | 149k (0.15M)  | 1.33% / 1.33%   | 59.33% (point_patch)   | 83.67% (history_patch) | 57.00% (EN-adapted)  | 0.062 / 0.071 / 0.045 | 1.69 / 1.64 / 1.67 |
| Spark-TTS-0.5B (50 Hz)        | 892k / 129k   | 0.67% / 1.67%   | 103.3–109.3% (shallow) | –                      | 21.00% (pre-head)    | 0.009 / 0.058         | 1.28 / 1.52        |

Table 3: Unified 15 EN (300 Whisper-normalized words, 298 raw words)
interface and adaptation probes into frozen LiquidCodec (en_female_01
reference; Qwen appears in Table 2). All six rows share the identical
zero-exposure text pool. Audio8 and ZipVoice are newly expanded onto
this unified protocol (Fig. 2(c) preserves the separate 3-unseen-speaker
ZipVoice generalization curve).

Turning to Contribution 2, Table 3 evaluates all five non-Qwen
architectures (six configurations) under the unified 15 EN protocol with
sub-1% bridge footprints (129k–892k parameters):

- •
  Deeper acoustic taps unlock linguistic content. On Audio8-TTS, tapping
  subframe features rather than summed discrete codes cuts WER by
  $`10\times`$ (54.00% $`\rightarrow`$5.33%). Likewise, CosyVoice-300M
  post-flow Mel features consistently outperform pre-flow semantic
  tokens at both 25 Hz and 50 Hz, with generated-domain adaptation
  reducing 25 Hz error further to 30.00%.
- •
  Warm-start adaptation outperforms small-pool fitting. For continuous
  flow-matching ZipVoice-Distill, zero-shot bridging reaches 3.67% WER,
  whereas incremental warm-start adaptation improves to 1.33%
  (surpassing native’s 2.00%) with strong speaker consistency (SIM-nat
  0.616); fitting from scratch on 16 single-speaker clips severely
  overfits spectral envelopes (ViSQOL 1.20 vs. 2.48).
- •
  Structural failure boundaries. Decoupled Spark-TTS fails at shallow
  semantic taps ($`>`$100% WER) and recovers only partial
  intelligibility at pre-head states (21.00% WER) with near-zero
  identity transfer. Coarse continuous VAE patches in VoxCPM2 remain at
  57%–84% WER across all taps, confirming that small local bridges
  cannot span separated speaker pathways or heavily compressed temporal
  grids.

### 5.3 Why the bridge can be small: local alignment, frame synchronization, and scaling

![](arxiv-2612-01594v1--8ca7bdaabfe4.figures/figure-3.webp)

Figure 3: Conceptual scale and empirical bridge minimality on
Qwen3-TTS-0.6B$`\rightarrow`$LiquidCodec. (a) Frozen endpoints (914.6M
Talker + 36.4M LiquidCodec Decoder = 951.0M, 99.84% of total parameters)
vs. the minimal trainable feedforward bridge (0.155% sliver at 1.48M,
zoomed down to 65.1k / 0.007%), adding just 0.86–5.45 ms per 10 s audio
on 4 CPU threads. (b) Pure-autoregressive (24 clips) variance explained
$`R^{2}`$ and MR-STFT SC across matched 200k-clip parameter scales
(25K–1.48M), plus matched 1.48M ablations ($`k=1`$ MLP,
$`\Delta=0,+1,+2`$), separate full-schedule deployed star (87.5%
$`R^{2}`$), and matched 100k-clip data scaling (1 h $`\rightarrow`$5 h
$`\rightarrow`$25 h).

Completing Contribution 2 via a controlled mechanistic case study on
Qwen3-TTS$`\rightarrow`$LiquidCodec, Table 4 and Fig. 3 isolate why
free-running Qwen trajectories align cleanly through an ultra-narrow
interface on the 168-clip held-out split (144 encoded + 24 pure-AR):

1.  1.  Intrinsic local correspondence without temporal context. On pure-AR
        trajectories, a 24.6k single-frame affine projection already
        explains 62.8% of target variance, while a schedule-matched 1.48M
        single-frame MLP ($`k=1`$, zero temporal context) reaches 85.9%
        $`R^{2}`$ (0.296 MR-STFT SC)—demonstrating that most cross-medium
        geometry is locally accessible at the 512-dim dequantized tap.
2.  2.  Tight frame-level synchronization and training-schedule refinement.
        Under a matched 200k-clip coordinate-Huber schedule at 1.48M
        parameters, strict causality ($`\Delta=0`$, 85.9% pure-AR $`R^{2}`$,
        0.298 MR-STFT SC) performs closely alongside $`\Delta=+1`$ (84.7% /
        0.308) and $`\Delta=+2`$ (85.0% / 0.299), indicating that
        short-budget alignment is governed primarily by current-frame
        locality rather than multi-frame lookahead. Extending the deployed
        $`\Delta=+1`$ (80 ms) streaming bridge across its full multi-stage
        schedule further lifts pure-AR $`R^{2}`$ to 87.5% and cuts MR-STFT
        SC to 0.262. Shifting evaluation targets by $`\pm 1`$ frame raises
        MSE by $`10\text{--}12\times`$ across the deployed and matched 1.48M
        models, confirming tight frame-level synchronization.
3.  3.  Parameter minimality and low-data saturation. Shrinking the bridge
        under the same 200k schedule to 513K, 194K, and 65K parameters (down
        to 0.0068% of frozen endpoints; $`<1`$ ms CPU latency at 65K)
        retains 82.7%, 77.4%, and 67.5% pure-AR $`R^{2}`$. Under a matched
        100k-clip schedule at 1.48M parameters, 1 h (72.9%) and 5 h (80.2%)
        converge within minutes on one GPU and nearly saturate full 25 h
        short-budget performance (80.6%, complete metrics in Table 4).

|                            |                                           |                            |                         |            |                           |            |                |
| -------------------------- | ----------------------------------------- | -------------------------- | ----------------------- | ---------- | ------------------------- | ---------- | -------------- |
| Study (schedule)           | Variant (Params / Endpoint %)             | RF / $`\Delta`$            | All 168 (16,805 frames) |            | Pure AR 24 (1,244 frames) |            | 4t-CPU ms/10s  |
|                            |                                           |                            | MSE / $`R^{2}`$         | MR-STFT SC | MSE / $`R^{2}`$           | MR-STFT SC | (RTF)          |
| Framewise baselines        | Single-frame affine (24.6k / 0.0026%)     | $`k=1,\Delta=0`$           | 0.1247 / 59.9%          | 0.617      | 0.1119 / 62.8%            | 0.537      | –              |
|                            | Affine + piecewise-linear ($`\sim`$25k)   | $`k=1,\Delta=0`$           | 0.1199 / 61.5%          | 0.614      | 0.1079 / 64.1%            | 0.539      | –              |
| Matched 1.48M (200k)       | 1.48M Single-frame MLP (1.477M / 0.155%)  | $`k=1,\Delta=0`$           | 0.0532 / 82.9%          | 0.361      | 0.0424 / 85.9%            | 0.296      | –              |
|                            | 1.48M Strict causal (1.477M / 0.155%)     | $`127,\Delta=0`$           | 0.0505 / 83.8%          | 0.353      | 0.0423 / 85.9%            | 0.298      | –              |
|                            | 1.48M 1-frame lookahead (1.477M / 0.155%) | $`127,\Delta=+1`$          | 0.0569 / 81.7%          | 0.370      | 0.0460 / 84.7%            | 0.308      | –              |
|                            | 1.48M 2-frame lookahead (1.477M / 0.155%) | $`127,\Delta=+2`$          | 0.0526 / 83.1%          | 0.354      | 0.0452 / 85.0%            | 0.299      | –              |
| Deployed (full sched.)     | 1.48M Streaming bridge (1.477M / 0.155%)  | $`\mathbf{127,\Delta=+1}`$ | 0.0445 / 85.7%          | 0.313      | 0.0375 / 87.5%            | 0.262      | 5.45 (0.00055) |
| Minimality (200k)          | Small 513K (512.6k / 0.0539%)             | $`127,\Delta=+1`$          | 0.0607 / 80.5%          | 0.409      | 0.0521 / 82.7%            | 0.355      | 2.58 (0.00026) |
|                            | Tiny 194K (194.0k / 0.0204%)              | $`15,\Delta=+1`$           | 0.0765 / 75.4%          | 0.491      | 0.0680 / 77.4%            | 0.431      | 1.49 (0.00015) |
|                            | Micro 65K (65.1k / 0.0068%)               | $`3,\Delta=+1`$            | 0.1092 / 64.9%          | 0.566      | 0.0978 / 67.5%            | 0.501      | 0.86 (0.00009) |
| Data scaling (1.48M, 100k) | 1 h Subset (549 streams)                  | $`127,\Delta=+1`$          | 0.0981 / 68.5%          | 0.511      | 0.0815 / 72.9%            | 0.435      | 5.45 (0.00055) |
|                            | 5 h Subset (2,882 streams)                | $`127,\Delta=+1`$          | 0.0722 / 76.8%          | 0.442      | 0.0595 / 80.2%            | 0.376      | 5.45 (0.00055) |
|                            | 25 h Full pool (19,842 streams)           | $`127,\Delta=+1`$          | 0.0705 / 77.3%          | 0.439      | 0.0584 / 80.6%            | 0.377      | 5.45 (0.00055) |

Table 4: Mechanism decomposition, parameter minimality, and data-scaling
ablations on Qwen3-TTS$`\rightarrow`$LiquidCodec. All rows evaluate the
identical 168-clip held-out set (16,805 total frames = 144 re-encoded +
24 pure-AR, 1,244 pure-AR frames). Each group states its exact training
schedule (details in Appendix A); MR-STFT SC denotes multi-resolution
STFT spectral convergence. CPU latency is measured isolated on 4
workstation threads (10.0 s = 125 frames, FP32).

## 6 On-device deployment case study: Qwen3-TTS + LiquidCodec

Addressing Contribution 3, we present a practical engineering case study
that pairs Qwen3-TTS-0.6B’s multilingual generation with LiquidCodec’s
fast CPU decoder beyond the strictly frozen regime of §5. The frozen
target decoder $`\mathcal{D}_{\mathrm{tgt}}`$ and all 16 embedding
tables and output heads remain untouched, while we apply practical
generator-side co-optimization—4-bit Q4_0 QAT, residual-predictor
distillation, and quantized-code bridge fine-tuning.

### 6.1 Grouped residual prediction with an unchanged interface

Once narrow-bridge stitching inherits LiquidCodec’s $`17.70\times`$
faster 4-thread CPU decoding (Table 7), on-device synthesis latency
becomes dominated by the generator’s 15 intra-frame serial residual
passes per 12.5 Hz frame. Because deeper RVQ codebooks refine local
detail with weaker conditional coupling (cf. SoundStorm \[11\]), these
serial residual passes can be reorganized into a shorter parallel
schedule.

Leaving the backbone outputs (hidden state and primary codebook
$`c_{t,0}`$), all 16 input embedding tables
$`\{\mathbf{E}_{j}\}_{j=0}^{15}`$, and all output heads intact, we
partition residual codebooks 1 through 15 into four geometric groups
$`G_{1}=\{1\}`$, $`G_{2}=\{2,3\}`$, $`G_{3}=\{4,\ldots,7\}`$, and
$`G_{4}=\{8,\ldots,15\}`$ of sizes $`|G_{g}|=2^{g-1}`$
($`g=1,\ldots,4`$; Fig. 4). In pass $`g`$, the predictor receives the
backbone prefix together with shared KV cache from prior passes and
predicts all codes in $`G_{g}`$ conditionally independently in parallel;
pass $`g+1`$ receives the variance-normalized group summary vector,
while the next time frame still receives the exact sum of all 16
codebook embeddings ($`j=0,\ldots,15`$):

```math
\bar{\mathbf{e}}_{t,g}=\frac{1}{\sqrt{|G_{g}|}}\sum_{j\in G_{g}}\mathbf{E}_{j}(c_{t,j}),\qquad\mathbf{z}^{\mathrm{loop}}_{t+1}=\sum_{j=0}^{15}\mathbf{E}_{j}(c_{t,j}). \tag{7}
```

For $`N=15`$, geometric grouping reduces serial intra-frame depth from
$`N`$ passes to $`\lceil\log_{2}(N+1)\rceil=4`$ passes without altering
the codebook vocabulary or inter-frame feedback interface. Note that all
$`N`$ output heads and embeddings are still evaluated, so grouping
reduces serial depth rather than total arithmetic FLOPs, and parallel
intra-group prediction approximates the original serial factorization.

![](arxiv-2612-01594v1--8ca7bdaabfe4.figures/figure-4.webp)

Figure 4: Grouped residual prediction with a preserved 16-codebook
inter-frame interface. Top: 15 serial residual passes (S15). Bottom:
four geometrically grouped passes of sizes $`\{1,2,4,8\}`$ (G4) using
Eq. (7). All 16 embedding tables and output heads remain frozen.

### 6.2 Low-bit adaptation and configuration definitions

We first apply straight-through-estimator (STE) quantization-aware
training (QAT) to the Talker backbone targeting Q4_0. Freezing the
adapted backbone, we distill logits ($`T=2.0`$ KL divergence),
feedback-embedding NMSE ($`0.15`$), and cross-entropy ($`0.1`$) from the
full-precision 5-layer BF16 teacher into a 3-layer residual predictor
(hidden=1024, heads=16) under either serial (S15) or grouped (G4)
execution, and then fine-tune the bridge on discrete codes produced by
the quantized system.

In Tables 5, 8, and 10: Qwen-Base runs the official Qwen3-TTS-0.6B
weights quantized to Q8_0 with its native 12.5 Hz decoder inside the
same four-thread OrTTS C++/GGML execution engine for backend parity.
Bridge-Q8 (S15) pairs the Q8_0 Talker with an unaligned 3-layer serial
predictor (S15) and bridge + LiquidCodec, so its
$`3.23\times`$–$`3.64\times`$ speedup reflects both decoder replacement
and $`5\to 3`$-layer predictor reduction. Bridge-Q4 combines a 4-bit QAT
backbone with LiquidCodec; Raw denotes unaligned checkpoints prior to
QAT/predictor distillation and bridge fine-tuning, while Aligned denotes
the adapted system. P5-Aligned pairs the Q4_0 backbone with the original
5-layer serial predictor (P5), whereas S15-Aligned and G4 both use the
3-layer distilled predictor (identical backbone and bridge update). By
default, bridged deployments run a lightweight repetition guard
(thresh=24 consecutive stalled frames triggering up to kicks=2 logit
penalties, after which stalled runs exit via loop-stop termination),
whereas Qwen-Base runs unguarded (thresh=0, kicks=0).

### 6.3 Deployment suites, overlap audit, and timing protocol

Deployment evaluation spans 44 unique zero-exposure texts (verified zero
overlap against a 3,914-utterance Stage II training/dev text pool):
Std-15 (5 unique texts $`\times`$ 3 seeds = 15 hot requests; its 6
English items comprise the EN-6 slice, 2 unique EN texts $`\times`$ 3
seeds), Zero-20 (20 unique texts encompassing the 5 Std-15 texts + 15
new prompts), MultiVoice-20 (the 5 Std-15 texts across 4 speakers:
zh_female_01, zh_male_01, en_female_01, en_male_01), and Blind-28 (24
completely disjoint unseen texts, 28 requests total with 4 EN prompts
paired both with Anchor A and Anchor B). Anchor A (zh_female_01, 5.60 s)
serves as the default prompt unless noted. Stage II ViSQOL evaluates
each delivered WAV against a _same-codes_ 24 kHz reference decoded from
the exact generated discrete codes by HF Qwen3-TTS’s official 12.5 Hz
(12Hz) decoder (both resampled to 16 kHz via resample_poly, Appendix A),
isolating acoustic-path distortion on identical discrete tokens.

All systems execute on four CPU threads without GPU or NPU accelerators
on Orin NX (Tegra234; Linux ARM64, arm64-dotprod) and Snapdragon 8+
(SM8475; Android ARM64, arm64-i8mm), with 1 warmup run followed by hot
evaluation reporting median warm RTF and time to first audio (TTFA).
Table 5 reports the default guarded configuration (thresh=24, kicks=2)
on bridged runs; on SM8475, unguarded re-runs show mild mobile DVFS
variance (e.g., G4 7.17$`\times`$ vs. 7.44$`\times`$).

### 6.4 Speed, stability, and uncertainty-quantified quality

| Processor              | Configuration               | Warm RTF | Speedup        | TTFA (ms) | EOS (n/r/s) | EN / ZH / MIX err      | SIM-ref | UTMOS | PQ   | ViSQOL   |
| ---------------------- | --------------------------- | -------- | -------------- | --------- | ----------- | ---------------------- | ------- | ----- | ---- | -------- |
| Orin NX (Tegra234)     | Qwen-Base (5L, Q8_0)        | 1.931    | 1.00$`\times`$ | –         | 15/0/0      | 1.28% / 0.00% / 1.33%  | 0.7389  | 3.680 | 7.56 | –        |
|                        | Bridge-Q8 (S15)             | 0.598    | 3.23$`\times`$ | 324       | 13/2/0      | 0.00% / 0.00% / 4.00%  | 0.6452  | 3.393 | 7.69 | 3.48     |
|                        | Bridge-Q4 (S15-Raw)         | 0.525    | 3.68$`\times`$ | 268       | 9/3/3       | 10.26% / 0.34% / 1.33% | 0.5674  | 3.078 | 7.66 | 3.36^(†) |
|                        | Bridge-Q4 (P5-Aligned, 5L)  | 0.743    | 2.60$`\times`$ | 339       | 15/0/0      | 3.21% / 0.34% / 5.33%  | 0.5797  | 3.527 | 7.74 | 3.46     |
|                        | Bridge-Q4 (S15-Aligned, 3L) | 0.524    | 3.68$`\times`$ | 286       | 14/1/0      | 1.28% / 0.00% / 4.00%  | 0.5688  | 3.587 | 7.83 | 3.57     |
|                        | Bridge-Q4 (G4, 3L)          | 0.317    | 6.09$`\times`$ | 238       | 15/0/0      | 0.00% / 0.00% / 2.67%  | 0.5615  | 3.344 | 7.77 | 3.35     |
| Snapdragon 8+ (SM8475) | Qwen-Base (5L, Q8_0)        | 2.292    | 1.00$`\times`$ | –         | 15/0/0      | 2.56% / 0.67% / 0.00%  | 0.7334  | 3.686 | 7.51 | –        |
|                        | Bridge-Q8 (S15)             | 0.629    | 3.64$`\times`$ | 336       | 14/1/0      | 1.28% / 0.00% / 5.33%  | 0.6405  | 3.395 | 7.74 | 3.52     |
|                        | Bridge-Q4 (S15-Raw)         | 0.589    | 3.89$`\times`$ | 311       | 14/0/1      | 0.00% / 0.67% / 2.67%  | 0.5931  | 2.967 | 7.57 | 3.27^(†) |
|                        | Bridge-Q4 (P5-Aligned, 5L)  | 0.803    | 2.85$`\times`$ | 366       | 15/0/0      | 0.64% / 0.00% / 0.00%  | 0.5911  | 3.606 | 7.76 | 3.50     |
|                        | Bridge-Q4 (S15-Aligned, 3L) | 0.534    | 4.29$`\times`$ | 259       | 15/0/0      | 1.28% / 0.34% / 1.33%  | 0.5579  | 3.652 | 7.85 | 3.64     |
|                        | Bridge-Q4 (G4, 3L)          | 0.308    | 7.44$`\times`$ | 218       | 15/0/0      | 0.00% / 0.00% / 0.00%  | 0.5413  | 3.301 | 7.79 | 3.34     |

Table 5: Deployment configurations on Std-15 across two ARM64 platforms
(4 CPU threads, no GPU/NPU). All intelligibility, SIM-ref, UTMOS, and PQ
means cover all $`n=15`$ hot requests per cell (including loop-stopped
failures). EOS counts give natural/rescued/loop-stop terminations out of 15. ^(†)ViSQOL evaluates EOS-terminated clips ($`n=12`$ Orin, $`n=14`$
SM8475 for S15-Raw; $`n=15`$ elsewhere) against same-codes official Qwen
12.5 Hz decodes. Paired bootstrap 95% CIs are detailed in Appendix B
(Table 9).

#### Joint adaptation recovers quality and stability without losing speed.

Across all $`n=15`$ requests on Std-15 (Table 5), aligning QAT,
predictor distillation, and quantized-code bridge tuning
(S15-Raw$`\rightarrow`$S15-Aligned) eliminates all loop-stop failures
($`3/15\to 0/15`$ and EN WER $`10.26\%\to 1.28\%`$ on Orin NX) and
restores UTMOS by +0.51 on Orin NX ($`3.078\to 3.587`$) and +0.69 on
Snapdragon 8+ ($`2.967\to 3.652`$; full 95% bootstrap CIs in Table 9),
reaching ViSQOL 3.57–3.64 and Audiobox PQ 7.83–7.85 while running
1.4–1.5$`\times`$ faster than 5-layer P5-Aligned.

#### Grouped residual prediction accelerates execution with bounded quality trade-offs.

Relative to S15-Aligned, geometric 4-group folding (G4) adds a further
$`1.65\times`$–$`1.73\times`$ speedup—achieving $`6.09\times`$ /
$`7.44\times`$ end-to-end acceleration over Qwen-Base (warm RTF 0.317 /
0.308; 0% EN/ZH error on Std-15; Table 5) at a moderate UTMOS trade-off
($`-0.24`$ on Orin NX, $`-0.35`$ on Snapdragon 8+). Importantly, SIM-ref
differences between S15-Aligned and G4 fall inside sampling noise (95%
CIs cross zero on both devices); the larger absolute native-vs-adapted
gap reflects Anchor-A speaker binding in Stage II rather than
four-speaker Stage I prompts.

#### Bit-exact bridge gains.

Holding all discrete generated tokens bit-exact across 48 runs
(Zero-20 + Blind-28), swapping in the aligned temporal bridge alone
raises same-codes ViSQOL by +0.061 on Zero-20 and +0.078 on Blind-28.

#### $`3\times 2`$ same-codes factorial isolation: decoder swap vs. geometric folding.

To isolate whether Stage II’s timbre shift comes from decoder
replacement or from geometric folding, we feed identical on-device
discrete codes (codes.i32) produced by P5-Aligned, S15-Aligned, and G4
across all 63 hot evaluation utterances (Std-15 + Zero-20 + Blind-28)
into either the frozen official Qwen 12.5 Hz native decoder
(Qwen-Native-12Hz) or LiquidCodec-Bridge. Table 6 (with 10,000-resample
paired bootstrap CIs) separates two orthogonal effects: First, nearly
the entire speaker-similarity change comes from replacing the decoder
rather than geometric folding: swapping in LiquidCodec-Bridge on
bit-exact codes lowers SIM-ref uniformly by $`\sim`$0.09–0.11 across all
three generators (SIM-nat 0.821–0.843) and lowers UTMOS by 0.39–0.55,
while consistently raising Audiobox PQ (+0.11–0.12) and CE (+0.26–0.32).
Second, 4-group geometric folding (S15-Aligned$`\rightarrow`$G4) incurs
no statistically significant speaker-similarity loss under either
decoder: paired SIM-ref CIs cross zero under both Qwen-Native-12Hz
(+0.004) and LiquidCodec-Bridge ($`-0.011`$), preserving intelligibility
(0/0/0% EN/ZH/MIX on Std-15 natively) at a bounded UTMOS cost ($`-0.34`$
native; $`-0.26`$ stitched). Distilling from 5 to 3 layers under the
native decoder also preserves predicted naturalness (UTMOS 3.996
$`\rightarrow`$4.126).

| Generator        | Decoder            | EN/ZH/MIX (%)  | SIM-ref | SIM-nat | UTMOS | PQ / CE     |
| ---------------- | ------------------ | -------------- | ------- | ------- | ----- | ----------- |
| P5-Aligned (5L)  | Qwen-Native-12Hz   | 0.91/0.31/0.96 | 0.672   | 1.000   | 3.996 | 7.62 / 5.43 |
| P5-Aligned (5L)  | LiquidCodec-Bridge | 1.64/0.63/2.55 | 0.573   | 0.821   | 3.602 | 7.73 / 5.74 |
| S15-Aligned (3L) | Qwen-Native-12Hz   | 0.73/0.42/2.55 | 0.655   | 1.000   | 4.126 | 7.66 / 5.55 |
| S15-Aligned (3L) | LiquidCodec-Bridge | 0.91/0.31/2.55 | 0.565   | 0.842   | 3.575 | 7.77 / 5.81 |
| G4 (3L)          | Qwen-Native-12Hz   | 0.73/0.42/0.96 | 0.659   | 1.000   | 3.787 | 7.62 / 5.39 |
| G4 (3L)          | LiquidCodec-Bridge | 1.09/0.63/2.23 | 0.554   | 0.843   | 3.319 | 7.74 / 5.71 |

Table 6: Stage II bit-exact $`3\times 2`$ same-codes factorial isolation
(Orin NX pooled across all 3 suites, $`n=63`$ hot runs). Identical
discrete codes.i32 trajectories produced on-device are decoded by the
official Qwen 12.5 Hz native decoder versus LiquidCodec-Bridge. The
Std-15 slice ($`n=15`$) exhibits consistent effect directions.

![](arxiv-2612-01594v1--8ca7bdaabfe4.figures/figure-5.webp)

Figure 5: Qwen-family deployment trade-offs and MultiVoice-20
spot-check. (a) Speedup vs. WavLM SIM-ref and UTMOS on Orin NX (solid)
and Snapdragon 8+ (dashed); dotted arrows denote QAT + distillation +
bridge alignment (+0.51 / +0.69 UTMOS). (b) MultiVoice-20 (4 speakers
$`\times`$ 5 utterances, Orin NX): raw SIM-ref, similarity ratio
$`r=\mathrm{SIM}_{\mathrm{G4}}/\mathrm{SIM}_{\mathrm{Qwen}}`$
($`0.63`$–$`0.89`$), and same-codes ViSQOL (3.43–3.85; mean 3.57).
Per-speaker ratios appear in Appendix B.

Fig. 5(b) and Appendix B detail MultiVoice-20 across four speakers
(similarity ratios
$`r=\mathrm{SIM}_{\mathrm{G4}}/\mathrm{SIM}_{\mathrm{Qwen}}\in[0.631,0.886]`$;
same-codes ViSQOL 3.43–3.85). Appendix C benchmarks our operating points
against nine external CPU systems, re-measuring Kokoro-82M on Orin NX in
matched offline whole-utterance mode and auditing MOSS-TTS-Nano’s early
EOS on one Orin seed.

## 7 Discussion and limitations

#### Why narrow stitching works—and when it stops.

Seen alongside PRH \[7\] and Plato’s Key \[8\], our results indicate
that representational convergence across independently trained models
extends into _free-running generative speech_. An ultra-narrow learned
bridge of under 0.16% parameters allows a frozen generator to adopt an
external frozen decoder’s acoustic or computational strengths whenever
the source cut exposes locally fused acoustic structure. At the same
time, our negative probes (Spark speaker decoupling, VoxCPM2 coarse VAE
patches, small-pool scratch overfitting, and Qwen$`\rightarrow`$Vocos
fidelity drop) underscore that local alignability depends strongly on
source–target representation geometry; likewise, the frame-synchronized
1.48M trajectory scaling and low-data 1–5 h curve established in our
Qwen3-TTS$`\rightarrow`$LiquidCodec case study serve as concrete
mechanistic evidence rather than a claimed architecture-invariant
constant.

#### Limitations and future directions.

First, our acoustic evaluations rely on automated full-reference and
reference-free judges with paired bootstrap CIs rather than formal human
MOS/ABX listening tests. Second, timing benchmarks target ARM64 CPUs and
isolated 4-thread x86_64 execution rather than GPU/NPU accelerators.
Third, while our Qwen3-TTS + LiquidCodec deployment case study isolates
decoder replacement from S15/G4 folding across 63 same-codes runs
(Table 6), generalizing this “stitch-then-optimize” workflow—pairing
narrow cross-medium bridges with generator-side co-optimization such as
quantization, distillation, or parallel residual schedules—to other
multi-codebook architectures and hardware accelerators, as well as
designing speaker-preserving narrow interfaces and omni-modal
speech–text or audio–video bridges, remains an open direction for future
work.

## 8 Conclusion

We asked whether a frozen pretrained speech generator can change its
acoustic medium through a $`\sim`$0.1% learned bridge into an
independently pretrained, frozen neural acoustic decoder. Across eight
tested pairings of six generators and three frozen decoders spanning
three decoding paradigms, narrow cross-medium composition enables frozen
models to share and inherit complementary capabilities at minimal
adaptation cost, governed by both positive enablers (deep fused taps and
warm-start adaptation) and structural limits (early speaker decoupling
and coarse temporal compression). In a controlled
Qwen3-TTS$`\rightarrow`$LiquidCodec mechanistic and deployment study,
this narrow interface converges from 1–5 h of data, operates with
one-frame lookahead ($`\Delta=+1`$), inherits a $`17.7\times`$ CPU
decoding speedup at $`<2\%`$ bridge overhead, and anchors a downstream
co-optimized pipeline reaching $`6.1\times`$–$`7.4\times`$ ARM64 CPU
speedups—pointing toward modular speech and omni-modal systems composed
cleanly from frozen foundation components.

## Author contributions

Shengjie Chen led the methodology, experiments, and manuscript writing.
Bohan Li contributed to conceptual framing, structural revision, and
reviewing and editing the manuscript.

## Open-source release and artifacts

Our primary open-source repository is hosted at
[https://www.modelscope.cn/models/OrientLuna/OrTTS-Qwen3-LFM-0.6B](https://www.modelscope.cn/models/OrientLuna/OrTTS-Qwen3-LFM-0.6B).
An initial release is already publicly available; the complete
open-source package—including full checkpoints, training and evaluation
code, standardized data and evaluation protocols, audio listening
panels, and a detailed technical report—is coming soon in the same
repository.

## Appendix A Implementation, Data Split, and Timing Protocols

#### Training pool, 168-clip split, and matched optimization schedules.

The Qwen3-TTS-0.6B$`\rightarrow`$LiquidCodec training pool contains
19,842 streams (1,127,568 frames; 25.06 h; 35 voices): 19,095 re-encoded
streams plus 747 free-running native AR streams (497 legacy native + 125
3-layer S15 + 125 5-layer P5). The held-out 168-clip dev set (16,805
frames; 0.37 h; 20 voices) comprises 144 re-encoded clips (15,561
frames) and 24 pure-AR clips (12 S15 + 12 P5, 1,244 frames). All Table 4
ablations initialize from the same training statistics and optimize
coordinate Huber loss ($`\delta=1.0`$, normalized by $`0.25\times`$ the
FSQ quantization interval, weight decay $`0.0`$, gradient clip $`1.0`$,
AdamW, cosine decay with 500-step linear warmup): the 200k-clip
ablations (§5.3 and parameter-minimality sweep) run 12,500 steps at
batch size 16 ($`\mathrm{lr}=3\times 10^{-4}\to 3\times 10^{-5}`$), and
the 100k-clip data-scaling sweep (1 h, 5 h, 25 h) runs 12,500 steps at
batch size 8 ($`\mathrm{lr}=2\times 10^{-4}\to 2\times 10^{-5}`$). The
deployed full-schedule 1.48M streaming bridge extends from a waveform +
coordinate warm-start through curriculum stages to 100k steps at
$`\mathrm{lr}=10^{-4}`$.

#### Endpoint and bridge parameter counts.

Qwen3-TTS-0.6B Talker has 914,643,008 parameters (speech_tokenizer =
170,557,441, native ConvNet decoder = 114,323,137). LiquidCodec totals
73,557,810 parameters, of which decoder + from_quantizer is 36,357,250.
Combined frozen inference endpoints for Qwen$`\rightarrow`$LiquidCodec
total 951,000,258 ($`\approx 951.0\text{M}`$). Stage I bridge
checkpoints contain: Qwen$`\rightarrow`$Liquid 1,476,656 (standard) down
to 65,120 (micro_65k), Qwen$`\rightarrow`$Mimi 1,714,688,
Qwen$`\rightarrow`$Vocos 474,464, ZipVoice$`\rightarrow`$Liquid 334,384,
CosyVoice$`\rightarrow`$Liquid 156,720, Audio8$`\rightarrow`$Liquid
154,352, VoxCPM2$`\rightarrow`$Liquid 148,512, Spark shallow 892,336 and
pre-head 129,376.

|                                    |                |                        |         |                                |
| ---------------------------------- | -------------- | ---------------------- | ------- | ------------------------------ |
| Path / Component                   | Params         | Latency (ms / 10 s)    | RTF     | Speedup (bridge share)         |
| Frozen Qwen native ConvNet decoder | 114.3M         | 4,843.67               | 0.48437 | 1.00$`\times`$                 |
| Frozen LiquidCodec decoder         | 36.4M          | 268.28                 | 0.02683 | 18.05$`\times`$                |
| Stitched: Micro 65K + LiquidCodec  | 65.1k + 36.4M  | 0.86 + 268.28 = 269.14 | 0.02691 | 18.00$`\times`$ (bridge 0.32%) |
| Stitched: Tiny 194K + LiquidCodec  | 194.0k + 36.4M | 1.49 + 268.28 = 269.77 | 0.02698 | 17.95$`\times`$ (bridge 0.55%) |
| Stitched: Small 513K + LiquidCodec | 512.6k + 36.4M | 2.58 + 268.28 = 270.86 | 0.02709 | 17.88$`\times`$ (bridge 0.95%) |
| Stitched: Std 1.48M + LiquidCodec  | 1.48M + 36.4M  | 5.45 + 268.28 = 273.73 | 0.02737 | 17.70$`\times`$ (bridge 1.99%) |

Table 7: Isolated 4-thread CPU decoder-path timing breakdown (125-frame,
10.0 s synthetic inputs @ 12.5 Hz; x86_64 workstation cores 8–15;
PyTorch 2.11.0+cu130 FP32; median over 10–30 runs after warmup; stitched
totals sum independently timed bridge and decoder medians excluding
codebook lookup).

#### Reference anchors.

Primary prompt Anchor A (zh_female_01, 5.60 s Mandarin female); Anchor B
(en_female_01, 4.83 s English female, used for unified 15 EN Stage I
probes and VoxMel-0.3B); MultiVoice-20 additionally pairs zh_male_01
(4.14 s) and en_male_01.

## Appendix B Deployment Suites, Uncertainty, and Controlled Ablations

#### Bit-exact 48-run bridge swap.

Across 48 runs with 100% bit-identical codes_sha256 (Zero-20 +
Blind-28), swapping in the aligned bridge increases same-codes ViSQOL by
$`+0.0610`$ ($`3.1859\to 3.2469`$) and $`+0.0782`$
($`3.2704\to 3.3486`$).

#### MultiVoice-20 per-speaker ratios.

On Orin NX (5 texts/speaker), the similarity ratio
$`r=\mathrm{SIM}_{\mathrm{G4}}/\mathrm{SIM}_{\mathrm{Qwen}}`$ is 0.771
(zh_female_01), 0.766 (zh_male_01), 0.886 (en_male_01), and 0.631
(en_female_01).

| Processor              | Suite (unique texts) | Configuration    | TTFA (ms) | Warm RTF | EN WER | ZH CER | MIX MER | SIM-ref | UTMOS | PQ   | ViSQOL |
| ---------------------- | -------------------- | ---------------- | --------- | -------- | ------ | ------ | ------- | ------- | ----- | ---- | ------ |
| Orin NX (Tegra234)     | Std-15 (5)           | P5-Aligned (5L)  | 339       | 0.743    | 3.21%  | 0.34%  | 5.33%   | 0.580   | 3.527 | 7.74 | 3.46   |
|                        |                      | S15-Aligned (3L) | 286       | 0.524    | 1.28%  | 0.00%  | 4.00%   | 0.569   | 3.587 | 7.83 | 3.57   |
|                        |                      | G4 (3L)          | 238       | 0.317    | 0.00%  | 0.00%  | 2.67%   | 0.562   | 3.344 | 7.77 | 3.35   |
|                        | Zero-20 (20)         | P5-Aligned (5L)  | 309       | 0.734    | 2.13%  | 1.08%  | 2.08%   | 0.601   | 3.551 | 7.72 | 3.41   |
|                        |                      | S15-Aligned (3L) | 258       | 0.526    | 1.06%  | 0.54%  | 2.08%   | 0.582   | 3.480 | 7.77 | 3.45   |
|                        |                      | G4 (3L)          | 209       | 0.316    | 2.66%  | 0.81%  | 2.08%   | 0.574   | 3.226 | 7.74 | 3.28   |
|                        | Blind-28 (24)        | P5-Aligned (5L)  | 317       | 0.736    | 0.00%  | 0.35%  | 1.40%   | 0.549   | 3.679 | 7.73 | 3.46   |
|                        |                      | S15-Aligned (3L) | 266       | 0.525    | 0.49%  | 0.35%  | 2.10%   | 0.551   | 3.636 | 7.72 | 3.54   |
|                        |                      | G4 (3L)          | 216       | 0.316    | 0.49%  | 1.05%  | 2.10%   | 0.535   | 3.372 | 7.73 | 3.40   |
| Snapdragon 8+ (SM8475) | Std-15 (5)           | P5-Aligned (5L)  | 366       | 0.803    | 0.64%  | 0.00%  | 0.00%   | 0.591   | 3.606 | 7.76 | 3.50   |
|                        |                      | S15-Aligned (3L) | 259       | 0.534    | 1.28%  | 0.34%  | 1.33%   | 0.558   | 3.652 | 7.85 | 3.64   |
|                        |                      | G4 (3L)          | 218       | 0.308    | 0.00%  | 0.00%  | 0.00%   | 0.541   | 3.301 | 7.79 | 3.34   |
|                        | Zero-20 (20)         | P5-Aligned (5L)  | 335       | 0.803    | 1.06%  | 0.54%  | 0.00%   | 0.605   | 3.519 | 7.70 | 3.36   |
|                        |                      | S15-Aligned (3L) | 282       | 0.600    | 1.06%  | 0.54%  | 0.00%   | 0.571   | 3.647 | 7.80 | 3.44   |
|                        |                      | G4 (3L)          | 216       | 0.319    | 2.13%  | 0.54%  | 0.00%   | 0.578   | 3.210 | 7.72 | 3.23   |
|                        | Blind-28 (24)        | P5-Aligned (5L)  | 334       | 0.793    | 0.00%  | 0.35%  | 2.10%   | 0.551   | 3.689 | 7.75 | 3.51   |
|                        |                      | S15-Aligned (3L) | 290       | 0.602    | 0.00%  | 0.70%  | 2.10%   | 0.550   | 3.699 | 7.76 | 3.60   |
|                        |                      | G4 (3L)          | 235       | 0.364    | 0.49%  | 0.70%  | 2.10%   | 0.535   | 3.333 | 7.75 | 3.30   |

Table 8: Three-suite breakdown across Std-15, Zero-20, and Blind-28 for
aligned 4-bit configurations. Across the three suites on Orin NX, MIX
token denominators are 75, 96, and 143 (314 pooled tokens, matching
Table 6).

|                                                     |               |                                  |                                  |                                  |
| --------------------------------------------------- | ------------- | -------------------------------- | -------------------------------- | -------------------------------- |
| Comparison / Contrast                               | Scope ($`n`$) | $`\Delta`$ UTMOS \[95% CI\]      | $`\Delta`$ SIM-ref \[95% CI\]    | $`\Delta`$ PQ \[95% CI\]         |
| S15-Raw $`\rightarrow`$S15-Aligned (Orin NX)        | Std-15 (15)   | $`+0.509`$ \[$`+0.309,+0.703`$\] | $`+0.001`$ \[$`-0.024,+0.023`$\] | –                                |
| S15-Raw $`\rightarrow`$S15-Aligned (SM8475)         | Std-15 (15)   | $`+0.685`$ \[$`+0.531,+0.830`$\] | $`-0.035`$ \[$`-0.066,-0.006`$\] | –                                |
| S15-Aligned $`\rightarrow`$G4 (Orin NX)             | Std-15 (15)   | $`-0.243`$ \[$`-0.458,-0.036`$\] | $`-0.007`$ \[$`-0.041,+0.026`$\] | $`-0.063`$ \[$`-0.169,+0.033`$\] |
| S15-Aligned $`\rightarrow`$G4 (SM8475)              | Std-15 (15)   | $`-0.351`$ \[$`-0.485,-0.223`$\] | $`-0.017`$ \[$`-0.043,+0.010`$\] | –                                |
| Decoder swap: P5-Aligned (Bridge $`-`$ Native)      | Pooled (63)   | $`-0.394`$ \[$`-0.467,-0.323`$\] | $`-0.099`$ \[$`-0.112,-0.087`$\] | $`+0.111`$ \[$`+0.083,+0.141`$\] |
| Decoder swap: S15-Aligned (Bridge $`-`$ Native)     | Pooled (63)   | $`-0.551`$ \[$`-0.629,-0.473`$\] | $`-0.089`$ \[$`-0.102,-0.077`$\] | $`+0.105`$ \[$`+0.076,+0.136`$\] |
| Decoder swap: G4 (Bridge $`-`$ Native)              | Pooled (63)   | $`-0.468`$ \[$`-0.542,-0.397`$\] | $`-0.105`$ \[$`-0.118,-0.092`$\] | $`+0.122`$ \[$`+0.082,+0.163`$\] |
| Folding: S15 $`\rightarrow`$G4 (Qwen-Native-12Hz)   | Pooled (63)   | $`-0.339`$ \[$`-0.410,-0.269`$\] | $`+0.004`$ \[$`-0.010,+0.019`$\] | $`-0.040`$ \[$`-0.108,+0.025`$\] |
| Folding: S15 $`\rightarrow`$G4 (LiquidCodec-Bridge) | Pooled (63)   | $`-0.256`$ \[$`-0.361,-0.146`$\] | $`-0.011`$ \[$`-0.030,+0.006`$\] | $`-0.023`$ \[$`-0.073,+0.024`$\] |

Table 9: Paired bootstrap 95% confidence intervals ($`B=10,000`$
resamples). Covers key Stage II transitions on Std-15 ($`n=15`$) and the
pooled $`3\times 2`$ same-codes factorial ($`n=63`$, Orin NX). All
intervals use a single canonical script (seed=20261130).

## Appendix C External CPU Operating-Point Matrix and Anomaly Root Causes

Figure 6 and Table 10 compare the adapted Qwen configurations against
nine external CPU baselines on 4 CPU threads. Raw request-log audits and
matched protocol re-benchmarking resolve both cross-platform
discrepancies:

- •
  Kokoro-82M (v1.1-zh) mode unification (streaming 2.25
  $`\rightarrow`$offline 3.99): The initial Orin NX vs. SM8475 gap
  (UTMOS 2.25 vs. 4.00) reflected an execution-mode mismatch rather than
  hardware—Orin NX initially ran in _streaming chunked mode_
  (streaming=1, chunks=23--103, degrading Mandarin UTMOS to 1.40–1.42),
  whereas SM8475 ran offline whole-utterance (chunks=1). Re-running
  Orin NX in matched offline whole-utterance mode (stream=0, chunks=1,
  identical Std-15 prompts and seeds) yields RTF 0.822, EN/ZH/MIX
  0/1.0/28.0%, PQ/CE 7.71/6.10, and UTMOS 3.99 (ZH 3.62, EN 4.51, MIX
  3.68), matching SM8475 offline quality (PQ/CE 7.71/6.11, UTMOS 4.00,
  EN/ZH/MIX 0/1.0/28.0%). Both Table 10 and Figure 6 report the unified
  offline protocol.
- •
  MOSS-TTS-Nano (100M bf16) EN WER (14.7% vs. 0.0%): On Orin NX, one
  seed of the 39-word long English prompt terminated early at 8.32 s
  (vs. 18.8–21.4 s on the other two seeds), contributing 19/39 deletion
  edits alongside 4 minor lexical edits across those two seeds
  ($`23/156=14.74\%`$ aggregate). On SM8475, all three seeds completed
  cleanly with 0 edits.

![](arxiv-2612-01594v1--8ca7bdaabfe4.figures/figure-6.webp)

Figure 6: Dual-platform 4-thread CPU speed and predicted quality. Left:
Orin NX (Linux ARM64); right: Snapdragon 8+ (Android ARM64).
(a) Multilingual systems on Std-15 (Kokoro-82M\* under matched offline
whole-utterance mode chunks=1 on both SoCs; ZipVoice\* evaluated on its
supported EN–ZH subset excluding unsupported MIX prompts); ring area
encodes Audiobox PQ. (b) English comparison on EN-6 (6 EN hot requests
from Std-15) vs. preset-voice baselines, where Kokoro-82M\* plots the
matched offline EN-6 slice (values in Table 10).

|                                      |                |                           |              |           |             |                                 |             |           |             |
| ------------------------------------ | -------------- | ------------------------- | ------------ | --------- | ----------- | ------------------------------- | ----------- | --------- | ----------- |
|                                      |                | Orin NX (Tegra234, Linux) |              |           |             | Snapdragon 8+ (SM8475, Android) |             |           |             |
| Configuration                        | Ref / langs    | RTF                       | EN/ZH/MIX    | PQ/CE     | UTMOS (SIM) | RTF                             | EN/ZH/MIX   | PQ/CE     | UTMOS (SIM) |
| Qwen-Base (12.5 Hz Q8_0)             | A / multi      | 1.931                     | 1.3/0/1.3    | 7.56/5.28 | 3.68 (.739) | 2.292                           | 2.6/0.7/0   | 7.51/5.25 | 3.69 (.733) |
| Bridge-Q8 (S15)                      | A / multi      | 0.598                     | 0/0/4.0      | 7.69/5.70 | 3.39 (.645) | 0.629                           | 1.3/0/5.3   | 7.74/5.73 | 3.40 (.641) |
| Bridge-Q4 (S15-Raw)                  | A / multi      | 0.525                     | 10.3/0.3/1.3 | 7.66/5.39 | 3.08 (.567) | 0.589                           | 0/0.7/2.7   | 7.57/5.42 | 2.97 (.593) |
| Bridge-Q4 (P5-Aligned)               | A / multi      | 0.743                     | 3.2/0.3/5.3  | 7.74/5.81 | 3.53 (.580) | 0.803                           | 0.6/0/0     | 7.76/5.81 | 3.61 (.591) |
| Bridge-Q4 (S15-Aligned)              | A / multi      | 0.524                     | 1.3/0/4.0    | 7.83/5.91 | 3.59 (.569) | 0.534                           | 1.3/0.3/1.3 | 7.85/5.94 | 3.65 (.558) |
| Bridge-Q4 (G4)                       | A / multi      | 0.317                     | 0/0/2.7      | 7.77/5.80 | 3.34 (.562) | 0.308                           | 0/0/0       | 7.79/5.74 | 3.30 (.541) |
| ZONOS3-Mini \[31\] (GGUF, ZAC-keep2) | A / multi      | 0.808                     | 0.6/0.3/0    | 7.38/5.14 | 3.35        | 1.291                           | 0/0/0       | 7.42/5.43 | 3.44        |
| ZipVoice-Distill \[16\]              | A / multi      | 0.686                     | 24.8/0.3/–   | 6.66/4.66 | 1.86        | 0.655                           | 22.9/0.3/–  | 6.59/4.74 | 1.88        |
| Audio8-TTS-Preview \[28\]            | A / multi      | 7.569                     | 0/0/0        | 7.51/5.30 | 3.48        | 14.901                          | 0/1.0/0     | 7.48/5.27 | 3.67        |
| VoxMel-0.3B \[30\]                   | B / multi      | 3.381                     | 0/0/0        | 7.30/5.81 | 3.40        | 8.325                           | 0/1.0/4.0   | 7.33/5.86 | 3.22        |
| MOSS-TTS-Nano \[32\] (100M bf16)     | A / multi      | 2.343                     | 14.7/1.0/1.3 | 7.04/4.93 | 2.73        | 1.944                           | 0/0/0       | 7.00/4.98 | 2.94        |
| Kokoro-82M \[33\] (v1.1-zh)          | preset / multi | 0.822                     | 0/1.0/28.0   | 7.71/6.10 | 3.99        | 1.776                           | 0/1.0/28.0  | 7.71/6.11 | 4.00        |
| PocketTTS \[34\]                     | preset / EN    | 0.769                     | –            | 7.81/–    | 4.43        | 0.872                           | –           | 7.85/–    | 4.27        |
| Kitten-Mini \[35\]                   | preset / EN    | 2.363                     | –            | 7.43/–    | 4.07        | 0.815                           | –           | 7.39/–    | 4.19        |
| Piper \[36\]                         | preset / EN    | 0.430                     | –            | 7.90/–    | 4.33        | 0.151                           | –           | 7.91/–    | 4.21        |

Table 10: Full dual-platform CPU system comparison matrix (4 CPU
threads). Multilingual rows use Std-15 (Kokoro-82M unified under offline
whole-utterance stream=0, chunks=1 on both SoCs); English preset rows
use preset prompts. EN-6 slice (RTF / UTMOS / PQ): Orin NX S15-Aligned
0.527 / 4.03 / 7.81, G4 0.318 / 4.06 / 7.69, Kokoro 0.828 / 4.51 / 8.03;
Snapdragon 8+ S15-Aligned 0.531 / 4.20 / 7.86, G4 0.308 / 3.92 / 7.73,
Kokoro 1.831 / 4.52 / 8.04.

## References

- \[1\] A. Défossez, J. Copet, G. Synnaeve, and Y. Adi. High fidelity
  neural audio compression. _Transactions on Machine Learning
  Research_, 2023. arXiv:2210.13438.
- \[2\] H. Siuzdak. Vocos: Closing the gap between time-domain and
  Fourier-based neural vocoders for high-quality audio synthesis. In
  _ICLR_, 2024. arXiv:2306.00814.
- \[3\] A. Défossez, L. Mazaré, M. Orsini, A. Royer, P. Pérez, H. Jégou,
  E. Grave, and N. Zeghidour. Moshi: a speech-text foundation model for
  real-time dialogue. arXiv:2410.00037, 2024.
- \[4\] Z. Lin, J. Yang, J. Luo, Z. Wang, F. Fan, and Z. Wu.
  BridgeCodec: Mamba enhanced neural audio codec with Schrödinger bridge
  at low bitrate. In _Interspeech_, pp. 1079–1084, 2026.
  arXiv:2610.15453.
- \[5\] K. Lenc and A. Vedaldi. Understanding image representations by
  measuring their equivariance and equivalence. In _CVPR_, 2015;
  _IJCV_, 2019.
- \[6\] Y. Bansal, P. Nakkiran, and B. Barak. Revisiting model stitching
  to compare neural representations. In _NeurIPS_, 2021.
  arXiv:2106.07682.
- \[7\] M. Huh, B. Cheung, T. Wang, and P. Isola. The Platonic
  Representation Hypothesis. In _ICML_, 2024. arXiv:2405.07987.
- \[8\] V. Cheng, J. Liu, M. Yau, and C. Ré. Plato’s Key. _Stanford Hazy
  Research Blog_, November 2026.
- \[9\] C. Wang et al. Neural codec language models are zero-shot text
  to speech synthesizers. arXiv:2301.02111, 2023.
- \[10\] J. Copet, F. Kreuk, I. Gat, T. Remez, D. Kant, G. Synnaeve,
  Y. Adi, and A. Défossez. Simple and controllable music generation. In
  _NeurIPS_, 2023. arXiv:2306.05284.
- \[11\] Z. Borsos, M. Sharifi, D. Vincent, E. Kharitonov, N. Zeghidour,
  and M. Tagliasacchi. SoundStorm: Efficient parallel audio generation.
  arXiv:2305.09636, 2023.
- \[12\] P. Anastassiou et al. Seed-TTS: A family of high-quality
  versatile speech generation models. arXiv:2406.02430, 2024.
- \[13\] Z. Du et al. CosyVoice: A scalable multilingual zero-shot
  text-to-speech synthesizer based on supervised semantic tokens.
  arXiv:2407.05407, 2024.
- \[14\] Z. Du, Y. Wang, Q. Chen, et al. CosyVoice 2: Scalable streaming
  speech synthesis with large language models. arXiv:2412.10117, 2024.
- \[15\] X. Wang, Z. Li, X. Chen, L. Xie, W. Xue, et al. Spark-TTS: An
  efficient LLM-based text-to-speech model with single-stream decoupled
  speech tokens. arXiv:2503.01710, 2025.
- \[16\] H. Zhu et al. ZipVoice: Fast and High-Quality Zero-Shot
  Text-to-Speech with Flow Matching. In _ASRU_, 2025. arXiv:2506.13053.
- \[17\] H. Hu, J. Xu, J.-Y. Lin, et al. Qwen3-TTS technical report.
  arXiv:2601.15621, 2026.
- \[18\] A. Tjandra et al. Meta Audiobox Aesthetics: Unified automatic
  quality assessment for speech, music, and sound.
  arXiv:2502.05139, 2025.
- \[19\] T. Saeki, D. Xin, W. Nakata, T. Koriyama, S. Takamichi, and
  H. Saruwatari. UTMOS: UTokyo-SaruLab system for VoiceMOS
  Challenge 2022. In _Interspeech_, 2022.
- \[20\] Liquid AI. LiquidCodec: High-fidelity audio tokenization
  optimized for speed. _Liquid AI Blog_, November 12, 2026.
  [https://www.liquid.ai/blog/liquidcodec](https://www.liquid.ai/blog/liquidcodec).
- \[21\] A. Radford et al. Robust speech recognition via large-scale
  weak supervision. In _ICML_, 2023.
- \[22\] Z. Gao et al. Paraformer: Fast and accurate parallel
  transformer for non-autoregressive end-to-end speech recognition. In
  _Interspeech_, 2022.
- \[23\] S. Chen et al. WavLM: Large-scale self-supervised pre-training
  for full stack speech processing. _IEEE Journal of Selected Topics in
  Signal Processing_, 16(6):1505–1518, 2022. arXiv:2110.13900.
- \[24\] Z. Mai, K. Zhang, F.-E. Wang, Z. K. Wang, A. Y. C. Chen,
  L. Xia, M. Sun, W.-L. Chao, and C.-H. Kuo. Revisiting model stitching
  in the foundation model era. In _CVPR_, pp. 41342–41351, 2026.
- \[25\] Liquid AI. Introducing LFM2.5: The next generation of on-device
  AI. _Liquid AI Blog_, 2026.
- \[26\] B. Durmus, E. Pacheco, Z. Nagengast, and A. Orhon. RVQ position
  aware speculative decoding for on device text to speech.
  arXiv:2609.37007, 2026.
- \[27\] M. Chinen, F. S. C. Lim, J. Skoglund, N. Gureev, F. O’Gorman,
  and A. Hines. ViSQOL v3: An open source production ready objective
  speech and audio metric. In _QoMEX_, 2020. arXiv:2004.09584.
  [https://github.com/google/visqol](https://github.com/google/visqol).
- \[28\] Edge0-AI. Audio8-TTS: Compact dual-AR multilingual speech
  synthesis.
  [https://github.com/Edge0-AI/Audio8_TTS](https://github.com/Edge0-AI/Audio8_TTS), 2026.
- \[29\] OpenBMB. VoxCPM2: Tokenizer-free multilingual speech generation
  via hierarchical diffusion-autoregressive modeling.
  arXiv:2606.06928, 2026.
- \[30\] VoxDance Lab. VoxMel: Wavelet-factorized autoregressive
  mel-spectrogram modeling for zero-shot speech synthesis.
  arXiv:2611.20254, 2026.
- \[31\] Zyphra. ZONOS3-Mini: Sparse mixture-of-experts real-time
  text-to-speech.
  [https://huggingface.co/Zyphra/ZONOS3-Mini](https://huggingface.co/Zyphra/ZONOS3-Mini), 2026.
- \[32\] OpenMOSS. MOSS-TTS-Nano: Real-time 100M-parameter
  autoregressive speech synthesis on CPUs.
  [https://github.com/OpenMOSS/MOSS-TTS-Nano](https://github.com/OpenMOSS/MOSS-TTS-Nano), 2026.
- \[33\] Hexgrad. Kokoro-82M: Open-weight lightweight speech synthesis.
  [https://github.com/hexgrad/kokoro](https://github.com/hexgrad/kokoro), 2025.
- \[34\] Kyutai Labs. PocketTTS: Lightweight offline CPU text-to-speech.
  [https://github.com/kyutai-labs/pocket-tts](https://github.com/kyutai-labs/pocket-tts), 2025.
- \[35\] KittenML. KittenTTS: Ultra-compact open-source speech synthesis
  models.
  [https://github.com/KittenML/KittenTTS](https://github.com/KittenML/KittenTTS), 2025.
- \[36\] Rhasspy. Piper: A fast, local neural text-to-speech system.
  [https://github.com/rhasspy/piper](https://github.com/rhasspy/piper), 2023.
