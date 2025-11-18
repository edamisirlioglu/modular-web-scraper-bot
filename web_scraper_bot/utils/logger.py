import logging
from logging.handlers import RotatingFileHandler


LOG_FILE = "scraper.log"


def get_logger(name: str):
    logger = logging.getLogger(name)
    # If the logger already has handlers, return it as-is
    if logger.handlers:
        return logger

    # Set the logging level (INFO logs and above will be recorded)
    logger.setLevel(logging.INFO)

    # Rotating file handler:
    # - Writes logs to 'scraper.log'
    # - Creates a new file when size exceeds 5MB
    # - Keeps 3 backup log files
    handler = RotatingFileHandler(LOG_FILE, maxBytes=5_000_000, backupCount=3, encoding="utf-8")

    # Format of each log entry
    fmt = logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s")
    handler.setFormatter(fmt)

    # Add file handler to logger
    logger.addHandler(handler)


    # Console handler (prints logs to terminal as well)
    ch = logging.StreamHandler()
    ch.setFormatter(fmt)
    logger.addHandler(ch)


    return logger