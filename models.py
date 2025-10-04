"""
AI Model Manager - Handles different AI model types and their configurations
"""

import os
import requests
import time
import random
from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
from datetime import datetime


class AIModel(ABC):
    """Abstract base class for AI models"""
    
    def __init__(self, model_type: str, api_key: Optional[str] = None, api_url: Optional[str] = None):
        self.model_type = model_type
        self.api_key = api_key
        self.api_url = api_url
    
    @abstractmethod
    def process_request(self, prompt: str, parameters: Dict[str, Any]) -> str:
        """Process a request with the model"""
        pass


class MockModel(AIModel):
    """Mock model for testing purposes"""
    
    def __init__(self):
        super().__init__("mock")
    
    def process_request(self, prompt: str, parameters: Dict[str, Any]) -> str:
        """Return mock response"""
        time.sleep(0.5)  # Simulate processing time
        mock_responses = [
            f"Mock response for: {prompt}",
            f"Processing your request about: {prompt}",
            f"Based on your input '{prompt}', here's what I can tell you...",
            f"Analysis of '{prompt}': This is a test response.",
            f"Looking at your query '{prompt}', my response would be...",
            f"Understanding your request '{prompt}', here's my analysis."
        ]
        return random.choice(mock_responses)


class GrokModel(AIModel):
    """Grok model implementation for x-ai/grok-4-fast:free API"""
    
    def __init__(self, api_key: Optional[str] = None, api_url: Optional[str] = None):
        super().__init__("grok", api_key, api_url or "https://openrouter.ai/api/v1/chat/completions")
        self.api_key = api_key or os.getenv("GROK_API_KEY")
    
    def process_request(self, prompt: str, parameters: Dict[str, Any]) -> str:
        """Process request with Grok model via OpenRouter API"""
        import requests
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        # Extract parameters with defaults
        model_name = parameters.get("model", "x-ai/grok-4-fast")  # Without :free suffix
        temperature = parameters.get("temperature", 0.7)
        max_tokens = parameters.get("max_tokens", 1000)
        
        payload = {
            "model": model_name,
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "temperature": temperature,
            "max_tokens": max_tokens
        }
        
        # Debug: Print the payload being sent
        print(f"Sending request to {self.api_url} with payload: {payload}")
        
        try:
            response = requests.post(self.api_url, headers=headers, json=payload)
            response.raise_for_status()
            
            data = response.json()
            # Extract the content from the response
            content = data['choices'][0]['message']['content']
            return content
        except requests.exceptions.RequestException as e:
            # If the API call fails, return an error message
            return f"Error calling Grok API: {str(e)}"
        except (KeyError, IndexError) as e:
            # If response format is unexpected, return an error message
            return f"Error parsing Grok API response: {str(e)}"
        except Exception as e:
            # For any other error, return an error message
            return f"Unexpected error calling Grok API: {str(e)}"
    
    def process_request_with_file(self, prompt: str, file_url: str, parameters: Dict[str, Any]) -> str:
        """Process request with Grok model including file upload"""
        import requests
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        # Extract parameters with defaults
        model_name = parameters.get("model", "x-ai/grok-4-fast")  # Updated default
        temperature = parameters.get("temperature", 0.7)
        max_tokens = parameters.get("max_tokens", 1000)
        
        # Determine file type based on extension
        file_ext = file_url.split('.')[-1].lower()
        file_type = "image" if file_ext in ['jpg', 'jpeg', 'png', 'gif', 'webp'] else file_ext
        
        payload = {
            "model": model_name,
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "files": [
                {"url": file_url, "type": file_type}
            ],
            "temperature": temperature,
            "max_tokens": max_tokens
        }
        
        try:
            response = requests.post(self.api_url, headers=headers, json=payload)
            response.raise_for_status()
            
            data = response.json()
            # Extract the content from the response
            content = data['choices'][0]['message']['content']
            return content
        except requests.exceptions.RequestException as e:
            # If the API call fails, return an error message
            return f"Error calling Grok API with file: {str(e)}"
        except (KeyError, IndexError) as e:
            # If response format is unexpected, return an error message
            return f"Error parsing Grok API response with file: {str(e)}"
        except Exception as e:
            # For any other error, return an error message
            return f"Unexpected error calling Grok API with file: {str(e)}"

class GeneralModel(AIModel):
    """General model implementation for custom API integration"""
    
    def __init__(self, api_key: Optional[str] = None, api_url: Optional[str] = None):
        super().__init__("general", api_key, api_url)
        self.api_key = api_key
    
    def process_request(self, prompt: str, parameters: Dict[str, Any]) -> str:
        """Process request with general model - implement your API here"""
        # This is where you'll add your specific API integration
        return f"[General Model] {prompt} (parameters: {parameters})"


class GPTModel(AIModel):
    """GPT model implementation"""
    
    def __init__(self, api_key: Optional[str] = None, api_url: Optional[str] = None):
        super().__init__("gpt", api_key, api_url or os.getenv("GPT_API_URL"))
        self.api_key = api_key or os.getenv("GPT_API_KEY")
    
    def process_request(self, prompt: str, parameters: Dict[str, Any]) -> str:
        """Process request with GPT model"""
        # In a real implementation, you would call the actual OpenAI API
        # For now, return mock response
        return f"[GPT Model] {prompt} (parameters: {parameters})"


class CustomModel(AIModel):
    """Custom model implementation"""
    
    def __init__(self, api_key: Optional[str] = None, api_url: Optional[str] = None):
        super().__init__("custom", api_key, api_url or os.getenv("CUSTOM_API_URL"))
        self.api_key = api_key or os.getenv("CUSTOM_API_KEY")
    
    def process_request(self, prompt: str, parameters: Dict[str, Any]) -> str:
        """Process request with custom model"""
        # In a real implementation, you would call your custom model
        # For now, return mock response
        return f"[Custom Model] {prompt} (parameters: {parameters})"


class AIModelManager:
    """Manager for different AI model types"""
    
    def __init__(self):
        self.models = {
            'mock': MockModel(),
            'general': GeneralModel(),
            'gpt': GPTModel(),
            'custom': CustomModel(),
            'grok': GrokModel()
        }
    
    def get_model(self, model_type: str) -> AIModel:
        """Get a model instance by type"""
        if model_type in self.models:
            return self.models[model_type]
        else:
            # Return mock model if requested model type doesn't exist
            return self.models['mock']
    
    def process_request(self, model_type: str, prompt: str, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Process a request with the specified model"""
        model = self.get_model(model_type)
        
        try:
            result = model.process_request(prompt, parameters)
            return {
                "success": True,
                "result": result,
                "model_type": model_type,
                "input_prompt": prompt,
                "parameters": parameters,
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "model_type": model_type,
                "input_prompt": prompt,
                "timestamp": datetime.now().isoformat()
            }
    
    def process_request_with_file(self, model_type: str, prompt: str, file_url: str, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Process a request with the specified model including file"""
        model = self.get_model(model_type)
        
        try:
            # Check if the model has the process_request_with_file method
            if hasattr(model, 'process_request_with_file'):
                result = model.process_request_with_file(prompt, file_url, parameters)
            else:
                result = model.process_request(prompt, parameters)
            
            return {
                "success": True,
                "result": result,
                "model_type": model_type,
                "input_prompt": prompt,
                "file_url": file_url,
                "parameters": parameters,
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "model_type": model_type,
                "input_prompt": prompt,
                "file_url": file_url,
                "timestamp": datetime.now().isoformat()
            }
    
    def list_models(self) -> Dict[str, str]:
        """List available models"""
        return {model_type: f"{model_type.title()} Model" for model_type in self.models.keys()}


# Global model manager instance
model_manager = AIModelManager()


def get_model_manager() -> AIModelManager:
    """Get the global model manager instance"""
    return model_manager