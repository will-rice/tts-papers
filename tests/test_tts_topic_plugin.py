import pytest

from papers_pipeline.config import TopicConfig
from papers_pipeline.models import Paper
from papers_pipeline.topics import TopicDecision, build_topic_gate
from topic_plugin import accept_topic


@pytest.mark.parametrize(
    ("title", "abstract", "decision"),
    [
        (
            "Zero-Shot Text-to-Speech",
            "A diffusion model for speech synthesis.",
            TopicDecision(True, "accepted"),
        ),
        (
            "Fast TTS",
            "A transformer that reads text aloud.",
            TopicDecision(True, "accepted"),
        ),
        (
            "Robust Speech Recognition",
            "A neural text-to-speech front end for automatic speech recognition.",
            TopicDecision(False, "matched excluded term: speech recognition"),
        ),
        (
            "Text-to-Speech in Classrooms",
            "A survey of teachers who use screen readers.",
            TopicDecision(False, "missing ML signal"),
        ),
        (
            "Neural Image Captioning",
            "A transformer model; code at https://example.test.",
            TopicDecision(False, "missing TTS signal"),
        ),
    ],
)
def test_accept_topic_applies_legacy_rule(
    paper: Paper, title: str, abstract: str, decision: TopicDecision
) -> None:
    candidate = paper.model_copy(update={"title": title, "abstract": abstract})

    assert accept_topic(candidate) == decision


@pytest.mark.parametrize(
    ("title", "abstract"),
    [
        (
            "Towards an AI to Win a Science Quiz",
            "The contest began in 1993; answers are read aloud by text-to-speech.",
        ),
        ("Luganda Text-to-Speech Machine", "A text-to-speech system for Uganda."),
        (
            "Preset-Voice Matching",
            "Organizations use speech-to-speech translation under privacy rules.",
        ),
    ],
)
def test_accept_topic_ignores_gan_inside_ordinary_words(
    paper: Paper, title: str, abstract: str
) -> None:
    """Words such as "began" or "Luganda" are not a GAN signal."""
    candidate = paper.model_copy(update={"title": title, "abstract": abstract})

    assert accept_topic(candidate) == TopicDecision(False, "missing ML signal")


@pytest.mark.parametrize(
    "model_name",
    ["GAN", "GANs", "gan", "StarGAN-VC", "CycleGAN", "WaveGAN", "HiFiGAN", "HiFi-GAN"],
)
def test_accept_topic_counts_gan_model_names_as_ml(
    paper: Paper, model_name: str
) -> None:
    """GAN and GAN model names, glued or hyphenated, count as an ML signal."""
    candidate = paper.model_copy(
        update={"title": "Text-to-Speech", "abstract": f"We use {model_name}."}
    )

    assert accept_topic(candidate) == TopicDecision(True, "accepted")


def test_papers_yml_plugin_reference_builds_repository_gate(paper: Paper) -> None:
    gate = build_topic_gate(TopicConfig(plugin="topic_plugin:accept_topic"))
    candidate = paper.model_copy(
        update={"title": "Neural Vocoder", "abstract": "A GAN vocoder."}
    )

    assert gate(candidate) == TopicDecision(True, "accepted")
