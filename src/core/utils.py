"""Utility functions"""
import logging
from typing import Any, Dict

logger = logging.getLogger(__name__)

def setup_logging(log_level: str = "INFO") -> None:
    """Setup logging configuration"""
    logging.basicConfig(
        level=getattr(logging, log_level.upper()),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

def dict_to_obj(data: Dict[str, Any]) -> object:
    """Convert dictionary to object"""
    class DictObject:
        def __init__(self, **kwargs):
            self.__dict__.update(kwargs)
    
    return DictObject(**data)

def validate_config(config: Dict[str, Any]) -> bool:
    """Validate configuration dictionary"""
    required_keys = ['api_host', 'api_port', 'database_url']
    return all(key in config for key in required_keys)
