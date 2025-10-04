"""
Test script for AI API Application Skeleton
"""

import requests
import json
import time

BASE_URL = "http://localhost:3000"

def test_rest_api():
    """Test the REST API endpoints"""
    print("Testing REST API endpoints...")
    
    # Test generic endpoint
    print("\n1. Testing /api/test (generic)...")
    response = requests.post(f"{BASE_URL}/api/test", 
                            headers={"Content-Type": "application/json"},
                            data=json.dumps({
                                "prompt": "Hello, how are you?",
                                "model_type": "mock",
                                "parameters": {"temperature": 0.7}
                            }))
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    
    # Test specific endpoints
    print("\n2. Testing /api/general/test...")
    response = requests.post(f"{BASE_URL}/api/general/test", 
                            headers={"Content-Type": "application/json"},
                            data=json.dumps({
                                "prompt": "Process this request",
                                "parameters": {"temperature": 0.8}
                            }))
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    
    print("\n3. Testing /api/grok/test...")
    response = requests.post(f"{BASE_URL}/api/grok/test", 
                            headers={"Content-Type": "application/json"},
                            data=json.dumps({
                                "prompt": "Tell me a joke about computers",
                                "parameters": {"temperature": 0.7}
                            }))
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    
    print("\n4. Testing /api/gpt/test...")
    response = requests.post(f"{BASE_URL}/api/gpt/test", 
                            headers={"Content-Type": "application/json"},
                            data=json.dumps({
                                "prompt": "Write a short poem",
                                "parameters": {"temperature": 0.9}
                            }))
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    
    print("\n5. Testing /api/custom/test...")
    response = requests.post(f"{BASE_URL}/api/custom/test", 
                            headers={"Content-Type": "application/json"},
                            data=json.dumps({
                                "prompt": "Perform custom analysis",
                                "parameters": {"temperature": 0.5}
                            }))
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    
    print("\n6. Testing /api/models (list available models)...")
    response = requests.get(f"{BASE_URL}/api/models")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    
    print("\n7. Testing /health endpoint...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")


def test_invalid_requests():
    """Test invalid requests"""
    print("\n\nTesting invalid requests...")
    
    # Test without prompt
    print("\n1. Testing without prompt...")
    response = requests.post(f"{BASE_URL}/api/test", 
                            headers={"Content-Type": "application/json"},
                            data=json.dumps({
                                "model_type": "mock"
                            }))
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    

if __name__ == "__main__":
    print("Starting tests for AI API Application Skeleton...")
    time.sleep(2)  # Give server time to start if running
    
    try:
        test_rest_api()
        test_invalid_requests()
        print("\n\nAll tests completed!")
    except requests.exceptions.ConnectionError:
        print(f"\n\nCould not connect to server at {BASE_URL}")
        print("Make sure the Flask application is running before executing tests")