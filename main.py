from util.check_dependencies import check_dependencies
from util.logger import init_logger
from util import file_handler
import os
import logging
import CONSTANTS
from util import tofu_handler

def main():
    init_logger()
    logger = logging.getLogger(__name__)
    logger.info("Starting LeapFrog Builder Service")
    if check_dependencies():
        # Dependencies are in place, continue with program
        logger.info("Dependencies installed successfully")
        working_directory = file_handler.working_dir()
        module_directory = file_handler.initialize_module_dir(working_dir=working_directory)
        repository_url = os.getenv("GIT_REPOSITORY_URL")
        file_handler.get_module(working_dir=module_directory, repository_url=repository_url)
        tofu_handler.initialize_tofu_environment(working_dir=module_directory)
        file_handler.clean_up_modules(module_directory)

if __name__ == "__main__":
    main()
