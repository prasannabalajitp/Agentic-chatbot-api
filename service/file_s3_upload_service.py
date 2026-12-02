import logging
import boto3
from botocore.exceptions import ClientError

from core.config import settings
from core.constants import constants

logger = logging.getLogger(__name__)

class S3Service:
    def __init__(self):
        self.bucket_name = settings.S3_BUCKET_NAME

        self.client = boto3.client(
            constants.S3,
            region_name=settings.AWS_REGION,
        )

    def upload_file(self, file, object_key: str, content_type: str) -> str:
        try:
            file.file.seek(0)
            self.client.upload_fileobj(
                Fileobj=file.file,
                Bucket=self.bucket_name,
                Key=object_key,
                ExtraArgs={
                    constants.CON_TYPE: content_type,
                },
            )

            self.client.generate_presigned_url(
                ClientMethod=constants.GET_OBJ,
                Params={
                    constants.BUCKET: self.bucket_name,
                    constants.KEY: object_key,
                    constants.CNTNT_DISP: constants.INLINE,
                },
                ExpiresIn=3600,
            )

            logger.info("File uploaded to S3 | Object KEY = %s", object_key)

        except ClientError:
            logger.exception(
                "S3 upload failed | object_key=%s",
                object_key,
            )
            raise

    def delete_file(self, object_key: str):
        try:
            self.client.delete_object(
                Bucket=self.bucket_name,
                Key=object_key,
            )

            logger.info("File deleted from S3 | object_key=%s", object_key)

        except ClientError:
            logger.exception("S3 file deletion failed | object_key=%s", object_key)
            raise

    def generate_view_url(self, object_key: str) -> str:
        try:
            return self.client.generate_presigned_url(
                ClientMethod=constants.GET_OBJ,
                Params={
                    constants.BUCKET: self.bucket_name,
                    constants.KEY: object_key,
                    constants.CNTNT_DISP: constants.INLINE,
                },
                ExpiresIn=3600,
            )

        except ClientError:
            logger.exception(
                "Failed to generate S3 view URL | object_key=%s",
                object_key,
            )
            raise

s3_service = S3Service()
