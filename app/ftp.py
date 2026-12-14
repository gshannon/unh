import logging
import os
from ftplib import FTP
from pathlib import Path

from dotenv import load_dotenv

from app import util

load_dotenv()

logger = logging.getLogger(__name__)

target_ip = os.environ.get("TARGET_IP", None)
target_user = os.environ.get("TARGET_USER", None)
target_password = os.environ.get("TARGET_PASSWORD", None)


def send_file(file_path) -> None:

    if not target_ip:
        logger.info("Skipping ftp, not target defined")
        return

    try:
        with FTP(target_ip, timeout=30) as ftp:
            ftp.login(target_user, target_password)

            logger.debug(f"Sending {file_path}...")
            with open(file_path, "rb") as local_file:
                filename = Path(file_path).name
                ftp.storbinary(f"STOR {filename}", local_file)
    except Exception as e:
        raise util.AppError(f"During ftp: {type(e).__name__}: {e}")
