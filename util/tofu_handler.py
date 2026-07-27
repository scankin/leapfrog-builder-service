import os
import logging
import subprocess

logger = logging.getLogger(__name__)

def initialize_tofu_environment(working_dir: str):
    try:
        if os.path.exists(working_dir):
            logger.info(f"Initializing tofu in {working_dir}")
            result = subprocess.call(args=[
                "tofu",
                "init"
            ],
            cwd=working_dir)
            print(result)
        else:
            logger.error(f"Working directory {working_dir} not found")
            raise FileNotFoundError
    except Exception as e:
        logger.exception(f"{e}")
    except FileNotFoundError:
        logger.exception(f"Working directory was not found, retrying...")