# Thinking is Talking

### Looped Transformers Natively Support Latent Communication

**Jiaheng Chen** · Harbin Institute of Technology, Shenzhen

[Paper](https://arxiv.org/pdf/2612.16395) · [arXiv](https://arxiv.org/abs/2612.16395) · [Code](https://github.com/11isnotavailable/Thinking-is-Talking) · [Contact](mailto:jiac41752@gmail.com) · [BibTeX](#citation)

> **Research Update — December 2026**
>
> Larger-scale experiments are underway. A revised manuscript and the corresponding code will be released soon.
>
> We welcome research discussions and potential collaborations.

## What if the interface for thinking were already an interface for communication?

Language models compute in continuous latent spaces, yet typically communicate through discrete text. Latent communication bypasses this conversion, but how can one model interpret another model's internal states?

**We find that suitable looped Transformers already possess a native communication interface.** In a directly recurrent architecture, the output of a computational module becomes its input in the next iteration. If a module can process its own output, another instance of the same module should be able to process it as well.

Two independently running instances with identical frozen weights can exchange internal states directly, without additional training, representation alignment, or text generation for the message itself.

<!-- HERO FIGURE: Paper Figure 1 (p. 3). Use the original full-width architecture diagram, including its concluding banner. Prefer the vector source or a high-resolution export. -->

*The same recurrent interface supports internal computation and communication between model instances.*

## 1. Models can communicate without translating their thoughts into text.

Does transferring an internal state actually transfer usable information?

We give a sender and a receiver different pieces of evidence, so neither instance can solve the controlled task alone. The sender communicates only its native states, and the receiver combines them with its own context. Ouro-1.4B reaches **90.63% accuracy**, compared with 89.84% when all evidence is provided as text. Shuffled states, matched random states, and no message remain near chance.

<!-- FIGURE: Paper Figure 3 (p. 4), controlled information transfer. -->

The phenomenon extends to natural-language evidence. When the sender alone sees the passage and the receiver alone sees the question and answer choices, Ouro-2.6B recovers nearly all of the performance gained by providing the full passage as text:

| Private-evidence task | No message | Native states | Full text |
| --- | ---: | ---: | ---: |
| RACE | 60.55% | **89.94%** | 91.41% |
| MCTest | 42.58% | **97.56%** | 97.66% |

*From Table 2: 256 questions per task; native-state accuracy averaged across four sender depths.*

## 2. Communication is an architectural property, not just a compatible layer pair.

Conventional Transformers can also exchange activations. The difference is that their communication interfaces generally need to be identified empirically and can depend on the model and task. In directly recurrent Transformers, the recurrent computation itself provides a shared interface.

<!-- PRIMARY FIGURE: Paper Figure 5 (p. 6), full sender–receiver compatibility matrices across four tasks. Render at full content width; allow zoom or click-to-expand. Optional tabs: Accuracy (Fig. 5), Message Gain (Fig. 10), Information Recovery (Fig. 11). -->

*Communication compatibility across models, tasks, and computation depths. Conventional Transformers exhibit localized regions of effective communication; Ouro exhibits broad compatibility across native recurrent boundaries.*

Across four distinct tasks, empirical interface selection recovers Ouro's first native recurrent boundary. A fixed receiver can also consume states from senders at different computation depths, including senders running beyond their default recurrence depth. This means that collaborating instances need not synchronize their computation depths within the evaluated settings.

<!-- SUPPORTING FIGURE: Paper Figure 4 (p. 5), fixed-interface cross-depth communication. Optional expandable details: Figure 6 (p. 7), up to 12 sender iterations, and Table 5 (p. 7), multi-sender communication. -->

### What makes a communication interface native?

Not all recurrent architectures exhibit the same behavior. Ouro and OrbitLM, two independently trained directly recurrent model families, exhibit effective state-only communication. Dory's additive recurrence also supports it, whereas Huginn's projective recurrence shows little state-only message gain in our evaluations and relies primarily on its input anchor.

<!-- FIGURES: Paper Figure 2 (p. 4), recurrent interface designs, and Figure 7 (p. 7), state-only communication. Display side by side on desktop, stacked on mobile. -->

These results suggest that **how a model reuses its internal states for computation matters for its ability to communicate.**

## 3. Collaboration need not require more generated tokens.

Model collaboration usually improves reasoning by spending more resources. What if models could share their internal computation instead of repeatedly generating intermediate text?

Native Latent Communication (NLC) enables two complementary forms of collaboration:

- **NLC-Direct:** intermediate agents perform recurrent computation and exchange internal states without generating text; only the final agent generates an answer.
- **NLC-Generated:** agents generate explicit reasoning and communicate the associated recurrent states.

<!-- PRIMARY FIGURE: Paper Figure 8 (p. 8), accuracy–generated-token–communication-payload trade-offs. Show both panels at readable size; preserve the logarithmic scales and payload legend. -->

In our ARC-C and GSM8K evaluations with Ouro-2.6B-Thinking:

- **10.62% fewer generated tokens than single-model reasoning**, with improved average accuracy and no increase in aggregate measured GPU time (NLC-Direct).
- **Over 2,500× smaller average communication payload than LatentMAS**, while matching its average accuracy and using 14.87% less measured GPU time (NLC-Direct).
- **Highest accuracy among the evaluated methods on both tasks**, with 95.31% on ARC-C and 98.44% on GSM8K (NLC-Generated).

Both NLC variants lie on the reported Pareto frontier across accuracy, generated tokens, and communication payload on both benchmarks.

*Results from Tables 6–7 and Figure 8 (64 questions per benchmark). Generated tokens, communication payload, and GPU time are distinct resource measures. These results characterize the evaluated configurations, not a universal efficiency guarantee.*

## Thinking and talking differ only in where the states come from.

Latent communication need not always be constructed from scratch. It may already exist within the architecture of a model.

Our findings suggest a direction for future model design: architectures in which internal computation and communication share a native interface, allowing independently operating instances to exchange information and collaborate without necessarily translating their internal states into language.

This work studies communication between instances with identical frozen weights. Whether such native interfaces can extend across heterogeneous models remains an open question.

## Citation

```bibtex
@misc{chen2026thinking,
  title={Thinking is Talking: Looped Transformers Natively Support Latent Communication},
  author={Chen, Jiaheng},
  year={2026},
  eprint={2612.16395},
  archivePrefix={arXiv},
  primaryClass={cs.LG},
  url={https://arxiv.org/abs/2612.16395}
}
```

<!-- IMPLEMENTATION NOTES FOR CODEX (not rendered):
This is the final editorial copy, not a README summary. Use the paper figures identified in the comments. Do not replace them with generic AI illustrations or link-only PDFs. Prioritize Figures 1, 5, and 8 visually. Figure 3 and the two-row Table 2 excerpt demonstrate information transfer; Figures 2, 4, and 7 provide supporting architectural evidence. Figures 6, 10, 11 and Table 5 are optional expandable details. Use original vector assets if available, and verify asset filenames against the repository. Do not expose the comments or this note on the website. If the results change in a later paper revision, synchronize numbers and figures before deployment. -->
