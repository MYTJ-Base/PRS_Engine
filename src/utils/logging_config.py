"""Logging configuration for the PRS Engine."""

import logging

def setup_logging(log_dir: str = 'data/logs') -> logging.Logger:
    """Configure logging for engine cycles and errors."""
    logger = logging.getLogger('PRS_Engine')
    logger.setLevel(logging.INFO)
    return logger
