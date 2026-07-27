import os
import logging
import subprocess
import CONSTANTS

logger = logging.getLogger(__name__)

## Initialize the working directory for the leapfrog builder service
def working_dir() -> str:
    leapfrog_working_directory = f"{CONSTANTS.DEFAULT_WORKING_DIRECTORY}/{CONSTANTS.DIRECTORY_NAME}"

    # Allow for working directory to be decided by environment variables
    if os.getenv("LEAPFROG_WORKING_DIRECTORY"):
        leapfrog_working_directory = f"{os.getenv("LEAPFROG_WORKING_DIRECTORY")}/{CONSTANTS.DIRECTORY_NAME}"
    
    logger.info(f"Creating working directory {leapfrog_working_directory}")
    try:
        os.makedirs(name=leapfrog_working_directory, exist_ok=True)
        logger.info(f"{leapfrog_working_directory} has been created successfully")
        return leapfrog_working_directory
    except Exception as e:
        logger.exception(f"{leapfrog_working_directory} could not be created: {e}")

## Create the module directory within the leapfrog directory
def initialize_module_dir(working_dir: str) -> str:
    module_directory = f"{working_dir}/{CONSTANTS.MODULE_DIRECTORY_NAME}"
    if not os.path.exists(module_directory):
        logger.info(f"Module directory does not exist, creating {module_directory}")
        os.makedirs(name=module_directory, exist_ok=True)

    return module_directory

## Clone the module to the module working directory
def get_module(working_dir: str, repository_url: str) -> str:
    module_directory = f"{working_dir}/{CONSTANTS.MODULE_DIRECTORY_NAME}"
    if not os.path.exists(module_directory):
        logger.info("Modules directory does not exist, creating...")
        os.makedirs(name=module_directory)
        logger.info(f"Modules directory created at: {module_directory}")
    try:
        logger.info(f"Cloning Repository {repository_url} into {module_directory}")
        clone_repo = subprocess.run(cwd=module_directory, args=["git", "clone", repository_url, "."],)
        print(clone_repo)
        return module_directory
    except Exception as e:
        logger.exception(f"Exception occured {e}")

## Post deployment, clean up the modules file
def clean_up_modules(working_dir: str):
    try:
        if os.path.exists(working_dir):
            logger.info(f"Cleaning up modules directory {working_dir}")
            files = os.listdir(working_dir)
            for file in files:
                path_to_delete = os.path.join(working_dir, file)
                if os.path.isdir(path_to_delete):
                    os.rmdir(path=path_to_delete)
                elif os.path.isfile(path_to_delete):
                    os.remove(path_to_delete)

    except Exception as e:
        logger.exception(f"{e}")