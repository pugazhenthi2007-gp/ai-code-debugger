"""
Configuration module for AI Code Debugger + Explainer
"""

import json
import os
from pathlib import Path
from typing import Dict, Any

class Config:
    """Configuration manager for the application"""
    
    def __init__(self):
        self.config_file = Path(__file__).parent.parent.parent / "config.json"
        self.default_config = self._get_default_config()
        self._load_config()
    
    def _get_default_config(self) -> Dict[str, Any]:
        """Get default configuration"""
        return {
            "app": {
                "name": "AI Code Debugger + Explainer",
                "version": "1.0.0",
                "author": "Engineering Education Tools",
                "description": "Comprehensive code debugging and explanation tool for engineering students"
            },
            "ui": {
                "theme": "light",
                "font_size": 12,
                "font_family": "Consolas",
                "window_width": 1400,
                "window_height": 900,
                "splitter_sizes": [560, 840]
            },
            "analysis": {
                "max_file_size": 1024 * 1024,  # 1MB
                "supported_languages": ["Python", "C++", "Java", "JavaScript", "C"],
                "file_extensions": {
                    "Python": [".py"],
                    "C++": [".cpp", ".h", ".hpp"],
                    "Java": [".java"],
                    "JavaScript": [".js"],
                    "C": [".c", ".h"]
                },
                "quality_thresholds": {
                    "excellent": 90,
                    "good": 70,
                    "fair": 50,
                    "poor": 0
                }
            },
            "education": {
                "target_audience": "Engineering Students in India",
                "focus_areas": [
                    "Debugging skills",
                    "Code understanding",
                    "Best practices",
                    "Exam preparation",
                    "Career development"
                ],
                "university_support": [
                    "Anna University",
                    "VTU",
                    "JNTU",
                    "Mumbai University",
                    "Delhi University",
                    "Pune University",
                    "GTU",
                    "KTU"
                ]
            },
            "features": {
                "syntax_checking": True,
                "code_explanation": True,
                "improvement_suggestions": True,
                "learning_resources": True,
                "quality_scoring": True,
                "concept_identification": True,
                "pattern_analysis": True
            },
            "paths": {
                "templates": "data/templates",
                "examples": "data/examples",
                "logs": "logs",
                "cache": "cache"
            }
        }
    
    def _load_config(self):
        """Load configuration from file"""
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    loaded_config = json.load(f)
                # Merge with default config to ensure all keys exist
                self.config = self._merge_configs(self.default_config, loaded_config)
            except (json.JSONDecodeError, IOError):
                self.config = self.default_config.copy()
        else:
            # Create config file with defaults
            self.config = self.default_config.copy()
            self.save_config()
    
    def _merge_configs(self, default: Dict[str, Any], loaded: Dict[str, Any]) -> Dict[str, Any]:
        """Merge loaded config with default config"""
        result = default.copy()
        
        for key, value in loaded.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = self._merge_configs(result[key], value)
            else:
                result[key] = value
        
        return result
    
    def save_config(self):
        """Save current configuration to file"""
        try:
            # Ensure config directory exists
            self.config_file.parent.mkdir(parents=True, exist_ok=True)
            
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=4, ensure_ascii=False)
        except IOError as e:
            print(f"Warning: Could not save config file: {e}")
    
    def get(self, key_path: str, default=None):
        """Get configuration value using dot notation"""
        keys = key_path.split('.')
        value = self.config
        
        for key in keys:
            if isinstance(value, dict) and key in value:
                value = value[key]
            else:
                return default
        
        return value
    
    def set(self, key_path: str, value):
        """Set configuration value using dot notation"""
        keys = key_path.split('.')
        config = self.config
        
        for key in keys[:-1]:
            if key not in config:
                config[key] = {}
            config = config[key]
        
        config[keys[-1]] = value
        self.save_config()
    
    def get_supported_languages(self) -> list:
        """Get list of supported programming languages"""
        return self.get('analysis.supported_languages', [])
    
    def get_file_extensions(self, language: str) -> list:
        """Get file extensions for a language"""
        return self.get(f'analysis.file_extensions.{language}', [])
    
    def get_quality_thresholds(self) -> Dict[str, int]:
        """Get quality score thresholds"""
        return self.get('analysis.quality_thresholds', {})
    
    def is_feature_enabled(self, feature: str) -> bool:
        """Check if a feature is enabled"""
        return self.get(f'features.{feature}', False)
    
    def get_ui_config(self) -> Dict[str, Any]:
        """Get UI configuration"""
        return self.get('ui', {})
    
    def get_education_config(self) -> Dict[str, Any]:
        """Get education-specific configuration"""
        return self.get('education', {})
