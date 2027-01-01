# Awesome Multimodal Evaluation Protocols

![Can we compare these scores? Blue and orange contours represent two overlapping evaluation runs.](assets/field-guide.svg)

**A field guide to comparing multimodal benchmark scores.** A protocol is the set of rules for what a model sees, which answers count and how they turn into a score.

[Example](#compare-two-runs) · [Cards](#protocol-cards) · [Checklist](#record-a-run) · [Evidence](#evidence)

## Compare two runs

Two synthetic [Video-MME-v2](cards/video-mme.md#video-mme-v2) runs use the same sample set and 64 frames per video. Both specify percentages. **Can you put them in the same column?**

![Run A scores individual questions from video frames. Run B adds subtitles and scores questions in groups of four.](assets/questions.svg)

[Run A](examples/video-v2-a.json) sees only frames and counts correct answers one question at a time. [Run B](examples/video-v2-b.json) also sees subtitles between frames. Its nonlinear score depends on how the four answers in each group fit together.

Run this offline from the repository root with Python 3.11+ and the standard library.

```bash
python3 \
  tools/protocol_check.py \
  compare \
  examples/video-v2-a.json \
  examples/video-v2-b.json
```

**Keep the scores separate.** The checker returns `not-protocol-matched`. Its `different_protocol_fields` list identifies the scoring rule (`metric`), how answers are combined (`aggregation`) and the inputs (`modality`).

Swap the second file to try the other [examples](examples/README.md).

- [video-v2-missing.json](examples/video-v2-missing.json) → `insufficient-metadata`. The answer parser is unknown.
- [video-v2-matched.json](examples/video-v2-matched.json) → `protocol-matched-as-recorded`. Different models, same recorded protocol.

All three comparisons exit with code 0. Use the JSON `status` to tell them apart.

For a [worked group-score versus accuracy example](https://aplus-nexus.github.io/blog/posts/multimodal-benchmark-comparability.html) and a [source-only audit of Gemini Helium’s published input conditions](https://aplus-nexus.github.io/blog/posts/video-mme-v2-audio-vs-frames.html), see Jiajun Wan’s research notes.

## Protocol cards

Three families, six variants and [13 original sources](#evidence). Each card explains when scores can be compared.

| Card | What to check first |
| :--- | :--- |
| **[Video-MME](cards/video-mme.md)** | Separate v1 from v2. Match frame sampling, subtitles, audio and grouping. |
| **[MMMU](cards/mmmu.md)** | Match the split (dev, validation or test) and the parser for open and multiple-choice answers. |
| **[MME](cards/mme.md)** | For the original MME, keep yes/no pairs intact. Distinguish perception, cognition and total points. |

[Machine-readable index](cards/index.json) · [Card schema](schema/card.schema.json)

## Record a run

Make one copy of [run A](examples/video-v2-a.json) per run. Follow the [run schema](schema/run.schema.json) as you replace the synthetic values.

1. **Data.** Pin the dataset revision, split and exact sample set. Keep track of any pairs or groups.
2. **Inputs.** Record what reached the model, including the prompt, frame sampling, subtitles and audio.
3. **Execution.** Identify the model and evaluator revisions, generation settings, backend and answer parser.
4. **Scoring.** Match the metric, unit, aggregation and treatment of missing answers.

Give each record a `record_id` and name the `benchmark`. Keep required keys, using `null` for unknown settings. MMMU also requires `question_type_coverage`, and MME requires `pairing`.

Use consistent names. The [checker](tools/protocol_check.py) compares strings exactly. A match cannot verify how the models ran or explain a score gap.

## Evidence

**Documented** claims point to papers, official instructions or implementation details. **Reported** observations come from public discussions such as [MME score drift](https://github.com/open-compass/VLMEvalKit/issues/523) and [MMMU answer parsing](https://github.com/open-compass/VLMEvalKit/issues/1617). They remain unverified here. Leave any unsupported detail **unknown**.

Find source locations and review dates in [Video-MME](cards/video-mme.md#sources), [MMMU](cards/mmmu.md#sources) and [MME](cards/mme.md#sources).

For context, see [VLMEvalKit](https://github.com/open-compass/VLMEvalKit), [lmms-eval](https://github.com/EvolvingLMMs-Lab/lmms-eval), [EvalScope’s benchmark index](https://evalscope.readthedocs.io/en/latest/get_started/supported_dataset/index.html) and [Hugging Face’s reproducibility guide](https://github.com/huggingface/evaluation-guidebook/blob/main/contents/troubleshooting/troubleshooting-reproducibility.md).

Check the catalog and run the tests from the repository root.

```bash
python3 \
  tools/protocol_check.py \
  validate
python3 -m unittest discover \
  -s tests -v
```

[Contribute a correction](CONTRIBUTING.md) · [Pilot scope](ROADMAP.md) · [Changelog](CHANGELOG.md)

---

**Catalog `0.1.0-preview`** · [MIT for code and tests · CC BY 4.0 for original text and schema data](LICENSE.md)

No model runs or score reproductions. No benchmark data, predictions or weights are included.
