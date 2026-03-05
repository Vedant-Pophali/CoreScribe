---
description: How to optimize faster-whisper to remove filler words without an LLM
---

# Whisper Clean Transcription Skill

When users request a speech-to-text (STT) pipeline that removes filler words (um, uh, like) but want to minimize computational cost (e.g., they don't want to run a secondary LLM like Ollama for grammar correction), you should use Whisper's `initial_prompt` feature.

## The Technique: `initial_prompt`

Whisper (and `faster-whisper`) accepts an `initial_prompt` argument. Whisper uses this prompt to condition the style, tone, and formatting of the output transcript. By providing a clean, well-punctuated prompt without filler words, Whisper will naturally try to match that style in the output.

### Implementation Example (Python with faster-whisper)

```python
from faster_whisper import WhisperModel

# 1. Load the model
whisper_model = WhisperModel("small.en", device="cpu", compute_type="int8")

# 2. Define the conditioning prompt
# Ensure the prompt contains NO filler words, has correct punctuation, 
# and explicitly states the desired formatting.
prompt = (
    "This is a clean, precise transcript without filler words like um, uh, er, ah, or like. "
    "The speaker is an Indian male from South India in his early 20s, speaking clear, professional English."
)

# 3. Transcribe with the initial_prompt
segments, info = whisper_model.transcribe(
    audio_file_or_stream, 
    beam_size=5,
    initial_prompt=prompt
)

# 4. Join segments
clean_text = " ".join([segment.text for segment in segments]).strip()
print(clean_text)
```

## When to use this skill

- When the user asks for "grammar correction" or "removing ums and uhs" but specifies low compute, fast latency, or explicit removal of secondary LLM models.
- When the user specifically mentions using a "prompt" or "initial_prompt" with Whisper.
- When generating lightweight, offline STT scripts.

## Limitations

- It is not perfect. Occasionally a strong filler word might slip through, but it drastically reduces them compared to a blank prompt.
- It does not completely rewrite or restructure sentences like an LLM would; it purely cleans up transcription artifacts. If the user strictly requires heavy grammatical restructuring, a secondary LLM is still required.
