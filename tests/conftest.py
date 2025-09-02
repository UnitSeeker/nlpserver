"""
Shared pytest fixtures for the NLP server testing suite.

This module contains common fixtures that can be used across all test files,
including Flask app configuration, test client setup, and mock data.
"""

import pytest
import tempfile
import os
import json
from unittest.mock import Mock, MagicMock
from typing import Dict, Any, Generator

import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

try:
    import nlpserver
except ImportError:
    nlpserver = None


@pytest.fixture
def app():
    """Create and configure a test Flask application instance."""
    if nlpserver is None:
        pytest.skip("nlpserver module not available")
    
    app = nlpserver.app
    app.config.update({
        "TESTING": True,
        "DEBUG": True,
    })
    return app


@pytest.fixture
def client(app):
    """Create a test client for the Flask application."""
    return app.test_client()


@pytest.fixture
def runner(app):
    """Create a test runner for the Flask application."""
    return app.test_cli_runner()


@pytest.fixture
def temp_dir():
    """Create a temporary directory for test files."""
    with tempfile.TemporaryDirectory() as temp_dir:
        yield temp_dir


@pytest.fixture
def sample_text():
    """Provide sample text for testing text processing endpoints."""
    return "This is a sample text for testing natural language processing functionality. It contains multiple sentences and should work well for various NLP tasks."


@pytest.fixture
def sample_html():
    """Provide sample HTML content for testing HTML processing endpoints."""
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Test Article</title>
        <meta name="description" content="This is a test article for NLP processing">
    </head>
    <body>
        <h1>Test Article Title</h1>
        <p>This is the first paragraph of the test article. It contains some useful information.</p>
        <p>This is the second paragraph with more content for testing purposes.</p>
    </body>
    </html>
    """


@pytest.fixture
def sample_url():
    """Provide a sample URL for testing URL-based endpoints."""
    return "https://example.com/test-article"


@pytest.fixture
def mock_spacy():
    """Mock spaCy library for testing without requiring model downloads."""
    mock_nlp = MagicMock()
    mock_doc = MagicMock()
    mock_ent = MagicMock()
    mock_ent.text = "Test Entity"
    mock_ent.label_ = "ORG"
    mock_doc.ents = [mock_ent]
    mock_nlp.return_value = mock_doc
    return mock_nlp


@pytest.fixture
def mock_polyglot_word():
    """Mock polyglot Word class for testing embeddings without model downloads."""
    mock_word = MagicMock()
    mock_word.neighbors = ["similar", "word", "test"]
    return mock_word


@pytest.fixture
def mock_polyglot_text():
    """Mock polyglot Text class for testing text analysis without model downloads."""
    mock_text = MagicMock()
    mock_text.polarity = 0.5
    mock_entity = MagicMock()
    mock_entity.tag = "PERSON"
    mock_entity.__str__ = lambda x: "John Doe"
    mock_text.entities = [mock_entity]
    return mock_text


@pytest.fixture
def mock_langid():
    """Mock langid library for consistent language detection testing."""
    def mock_classify(text):
        return ("en", 0.95)
    
    mock_langid = MagicMock()
    mock_langid.classify = mock_classify
    return mock_langid


@pytest.fixture
def mock_gensim_summarize():
    """Mock gensim summarization for testing without full model requirements."""
    def mock_summarize_func(text, word_count=None):
        words = text.split()
        if word_count and len(words) > word_count:
            return " ".join(words[:word_count])
        return " ".join(words[:len(words)//2])
    
    return mock_summarize_func


@pytest.fixture
def mock_requests():
    """Mock requests library for testing HTTP-based endpoints."""
    mock_response = MagicMock()
    mock_response.text = """
    <html><body><h1>Test Article</h1><p>Article content here.</p></body></html>
    """
    mock_response.status_code = 200
    
    mock_requests = MagicMock()
    mock_requests.get.return_value = mock_response
    return mock_requests


@pytest.fixture
def mock_newspaper_article():
    """Mock newspaper Article class for testing article extraction."""
    mock_article = MagicMock()
    mock_article.title = "Test Article Title"
    mock_article.text = "This is the extracted article text content."
    mock_article.authors = ["Test Author"]
    mock_article.top_image = "https://example.com/image.jpg"
    mock_article.canonical_link = "https://example.com/article"
    mock_article.meta_data = {"description": "Test article description"}
    mock_article.meta_description = "Test article description"
    mock_article.publish_date = None
    mock_article.source_url = "https://example.com"
    mock_article.meta_lang = "en"
    mock_article.article_html = "<p>This is the extracted article text content.</p>"
    
    return mock_article


@pytest.fixture
def mock_afinn():
    """Mock afinn sentiment analyzer for consistent testing."""
    mock_afinn = MagicMock()
    mock_afinn.score.return_value = 2.0
    return mock_afinn


@pytest.fixture
def expected_default_data():
    """Provide expected default response structure for API endpoints."""
    return {
        'web64': {
            'app': 'nlpserver',
            'version': '1.0.1',
            'last_modified': '2019-01-15',
            'documentation': 'http://nlpserver.web64.com/',
            'github': 'https://github.com/web64/nlp-server',
            'endpoints': ['/status', '/gensim/summarize', '/polyglot/neighbours', 
                         '/langid', '/polyglot/entities', '/polyglot/sentiment', 
                         '/newspaper', '/readability', '/spacy/entities', '/afinn'],
        },
        'message': 'NLP Server by web64.com'
    }


@pytest.fixture
def api_test_params():
    """Provide common test parameters for API endpoints."""
    return {
        'text': 'This is a test sentence for NLP processing.',
        'lang': 'en',
        'word': 'test',
        'url': 'https://example.com/test',
        'html': '<html><body><p>Test content</p></body></html>',
        'word_count': 10
    }


@pytest.fixture(autouse=True)
def mock_import_errors():
    """Automatically mock import errors for optional dependencies during testing."""
    original_import = __builtins__.__import__
    
    def mock_import(name, *args, **kwargs):
        # Allow importing test modules normally
        if name.startswith('test') or name in ['pytest', 'unittest', 'mock']:
            return original_import(name, *args, **kwargs)
        
        # For NLP libraries, return mocks or raise ImportError based on test needs
        try:
            return original_import(name, *args, **kwargs)
        except ImportError:
            # Create a mock module for missing dependencies
            mock_module = MagicMock()
            mock_module.__name__ = name
            return mock_module
    
    # This fixture automatically handles import issues during testing
    yield mock_import


@pytest.fixture
def json_response_checker():
    """Utility fixture to check JSON responses from API endpoints."""
    def check_response(response, expected_keys=None, status_code=200):
        """
        Check if response is valid JSON and contains expected keys.
        
        Args:
            response: Flask test response object
            expected_keys: List of keys that should be present in response
            status_code: Expected HTTP status code
        """
        assert response.status_code == status_code
        assert response.content_type == 'application/json'
        
        data = json.loads(response.data)
        
        if expected_keys:
            for key in expected_keys:
                assert key in data, f"Expected key '{key}' not found in response"
        
        return data
    
    return check_response


@pytest.fixture
def mock_file_operations():
    """Mock file operations for testing file-related functionality."""
    mock_ops = MagicMock()
    mock_ops.read_file = MagicMock(return_value="Mock file content")
    mock_ops.write_file = MagicMock(return_value=True)
    mock_ops.file_exists = MagicMock(return_value=True)
    return mock_ops