from voice_agent.config import load_config


def test_local_speech_needs_only_llm_key(base_env):
    cfg = load_config(
        {
            **base_env,
            "STT_PROVIDER": "whisper",
            "STT_MODEL": "small",
            "TTS_PROVIDER": "piper",
            "TTS_VOICE": "vi_VN-vais1000-medium",
        }
    )
    cfg.validate()
    assert cfg.required_providers() == {"openai"}
    assert cfg.summary()["stt"] == "whisper:small"
