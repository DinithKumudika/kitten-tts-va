import yaml
from pydantic import BaseModel
from typing import Optional

class ModelConfig(BaseModel):
    repo_id: str

class TTSEngineConfig(BaseModel):
    device: str

class LLMEngineConfig(BaseModel):
     model_id: str

class PathsConfig(BaseModel):
    model_cache: str
    output: str

class GenerationDefaultsConfig(BaseModel):
    speed: float
    language: str
    voice: str

class AudioOutputConfig(BaseModel):
    format: str
    sample_rate: int

class UIConfig(BaseModel):
    theme: str
    title: str
    description: str

class AppConfig(BaseModel):
    model: ModelConfig
    tts_engine: TTSEngineConfig
    llm_engine: LLMEngineConfig
    paths: PathsConfig
    generation_defaults: GenerationDefaultsConfig
    audio_output: AudioOutputConfig
    ui: UIConfig

def load_config(file_path: str = "config.yaml") -> AppConfig:
    with open(file_path, "r", encoding="utf-8") as file:
        config_dict = yaml.safe_load(file)
    return AppConfig(**config_dict)

config = load_config()
