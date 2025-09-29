import logging
from datetime import datetime

def setup_logger(log_file='bot.log'):
    """Set up a logger that writes to a file with structured format."""
    logger = logging.getLogger('BasicBotLogger')
    logger.setLevel(logging.INFO)

    file_handler = logging.FileHandler(log_file)
    file_handler.setLevel(logging.INFO)

    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s', datefmt='%Y-%m-%dT%H:%M:%S%z')
    file_handler.setFormatter(formatter)

    if not logger.handlers:
        logger.addHandler(file_handler)

    return logger

def log_action(logger, level, action, details, response=None, error=None):
    """Log a structured entry. Details is a dict of non-sensitive info."""
    msg = f"Action: {action}"
    if details:
        msg += f" | Details: {details}"
    if response:
        msg += f" | Response: {response}"
    if error:
        msg += f" | Error: {error}"
    logger.log(getattr(logging, level.upper()), msg)