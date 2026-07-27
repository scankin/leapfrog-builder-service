import subprocess
import logging
from time import sleep

logger = logging.getLogger(__name__)
max_retries = 10

def check_dependencies() -> bool:
    logger.info("Checking installed dependencies")

    try:
        result = None
        retry = 0
        while retry <= max_retries:
            try:
                logger.info(f"Attempt {retry}/{max_retries}: Checking installed dependencies")
                result = subprocess.run(
                    [
                        "tofu",
                        "--version"
                    ],
                    capture_output=True
                )

                if result.returncode == 0:
                    break

            except FileNotFoundError:
                logger.warning("OpenTofu is not installed, waiting 10s and retrying")
                sleep(10.0)
                retry += 1
        
        if result == None:
            raise Exception("Dependency 'OpenTofu' is not installed")
        if result.returncode != 0:
            raise Exception("Dependency 'OpenTofu' is not installed")
    
        return True
        
    except Exception as e:
        logger.exception("Dependencies not installed")
        print(f"ERROR: {e}")
        return False
    