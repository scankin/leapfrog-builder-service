from functions import check_dependencies
from util.logger import init_logger
import logging

def main():
    init_logger()
    logger = logging.getLogger(__name__)
    logger.info("Starting LeapFrog Builder Service")
    if check_dependencies.check_dependencies():
        print("Dependencies are installed")


if __name__ == "__main__":
    main()
