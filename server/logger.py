# logging is a standard Python module used for logging messages
import logging

# This function creates and configures a logger, the logger is named "ragbot" by default
def setup_logger(name="ragbot"):


    
    # Create the logger object
    logger=logging.getLogger(name)
    # Record everything from DEBUG level and above
    logger.setLevel(logging.DEBUG)

    #StreamHandler() → prints logs to terminal / console
    ch=logging.StreamHandler()
    ch.setLevel(logging.DEBUG)

    # formatter
    # | Part            | Meaning                |
    # | --------------- | ---------------------- |
    # | `%(asctime)s`   | Time when log happened |
    # | `%(levelname)s` | DEBUG / INFO / ERROR   |
    # | `%(message)s`   | Your actual message    |
    formatter=logging.Formatter("[%(asctime)s] [%(levelname)s] -  %(message)s ")

    # Set the formatter for the console handler
    ch.setFormatter(formatter)

    # Add the console handler to the logger if it doesn't already have handlers
    if not logger.hasHandlers():
        logger.addHandler(ch)

    return logger




# Create a global logger instance that can be imported and used in other modules

logger=setup_logger()