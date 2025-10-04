# Configuration file for AI API Application Skeleton

class Config:
    """Base configuration class"""
    SECRET_KEY = 'your-secret-key-here'
    MODEL_TYPES = {
        'default': {
            'name': 'Default Model',
            'endpoint': '/api/test',
            'description': 'Basic model for testing'
        },
        'general': {
            'name': 'General Model',
            'endpoint': '/api/general/test',
            'description': 'General purpose model for API integration'
        },
        'grok': {
            'name': 'Grok Model',
            'endpoint': '/api/grok/test',
            'description': 'x-ai/grok-4-fast:free model via OpenRouter'
        },
        'gpt': {
            'name': 'GPT Model',
            'endpoint': '/api/gpt/test',
            'description': 'Text-based language model'
        },
        'custom': {
            'name': 'Custom Model',
            'endpoint': '/api/custom/test',
            'description': 'Custom model endpoint'
        }
    }
    
    # Default parameters for models
    DEFAULT_PARAMS = {
        'temperature': 0.7,
        'max_tokens': 150,
        'top_p': 0.9,
        'frequency_penalty': 0.0,
        'presence_penalty': 0.0
    }
    
    # API Keys (loaded from environment)
    GENERAL_API_KEY = None
    GPT_API_KEY = None
    CUSTOM_API_KEY = None
    GROK_API_KEY = None


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = True


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False


# Default configuration
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}