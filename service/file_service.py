from repository.file_repository import FileRepository
from service.document_parser_service import DocumentParser
from service.embedding_service import EmbeddingService
from service.file_s3_upload_service import s3_service
from models.response_model import CreateFileResponse

from core.constants import constants
from exceptions.application import ResourceNotFoundError

from uuid import uuid4

import logging

logger = logging.getLogger(__name__)

class FileService:

    def __init__(self, file_repository: FileRepository, document_service: DocumentParser, embedding_service: EmbeddingService):
        self.file_repository = file_repository
        self.document_service = document_service
        self.embedding_service = embedding_service
        self.s3_service = s3_service

    def get_file_view_url(self, user_id: str, file_id: str):
        file_record = self.file_repository.get_file(
            user_id=user_id,
            file_id=file_id,
        )

        if not file_record:
            raise ResourceNotFoundError(
                constants.FILE_NOT_FOUND,
                code=constants.FILE_NOT_FOUND,
            )

        return self.s3_service.generate_view_url(
            object_key=file_record[constants.OBJ_KEY],
        )

    async def create_file_service(self, user_id, thread_id, file):        
        file_id = str(uuid4())
        object_key = None
        file_record = None
        try: 
            documents = await self.document_service.extract_documents(file)

            if isinstance(documents, Exception):
                raise documents

            object_key = (
                f"users/{user_id}/threads/{thread_id}/"
                f"{file.filename}"
            )

            self.s3_service.upload_file(file=file, object_key=object_key, content_type=file.content_type)

            file_record = self.file_repository.create_file(
                user_id=user_id,
                thread_id=thread_id,
                file_id=file_id,
                file_name=file.filename,
                content_type=file.content_type,
                file_size=(
                    file.size if hasattr(file, constants.SIZE) else None
                ),
                object_key=object_key
            )

            self.file_repository.update_status(
                user_id=user_id,
                file_id=file_id,
                status=constants.PROCESSING,
            )

            self.embedding_service.index_document(
                user_id=user_id,
                thread_id=thread_id,
                file_id=file_id,
                file_name=file.filename,
                documents=documents,
            )

            self.file_repository.update_status(
                user_id=user_id,
                file_id=file_id,
                status=constants.INDEXED
            )

            logger.info("Document successfully indexed | file_id=%s", file_id)

            return CreateFileResponse(
                file_id=file_id,
                thread_id=file_record[constants.THREAD_ID],
                created_at=str(file_record[constants.CREATED_AT]),
                file_name=file.filename,
            )

        except Exception:
            logger.exception("File upload or processing failed | file_id=%s", file_id)
            try:
                self.embedding_service.delete_embeddings(file_id)

            except Exception:
                logger.exception("Embedding cleanup failed | file_id=%s", file_id)
            
            if file_record:
                try:
                    self.file_repository.update_status(
                        user_id=user_id,
                        file_id=file_id,
                        status=constants.FAILED,
                    )
                except Exception:
                    logger.exception("Failed to update document status | file_id=%s", file_id)
            elif object_key:
                try:
                    self.s3_service.delete_file(object_key=object_key)
                except Exception as e:
                    logger.exception("S3 upload cleanup failed | object_key=%s")
            raise
    
    
    def get_file_service(self, user_id: str, file_id: str):
        file = self.file_repository.get_file(user_id, file_id=file_id)
        if not file:
            raise ResourceNotFoundError(
                constants.FILE_NOT_FOUND,
                code=constants.FILE_NOT_FOUND
            )
        
        return CreateFileResponse(
            file_id=file[constants.FILE_ID],thread_id=file[constants.THREAD_ID], created_at=str(file[constants.CREATED_AT]),file_name=file[constants.FILE_NAME]
        )

        
    def get_user_files(self, user_id: str):
        user_files = self.file_repository.get_user_files(user_id=user_id)
        if not user_files:
            raise ResourceNotFoundError(
                constants.NO_FILES,
                code=constants.NO_FILES
            )
        return [
                CreateFileResponse(
                    file_id=file_doc[constants.FILE_ID], 
                    thread_id=file_doc[constants.THREAD_ID], 
                    created_at=str(file_doc[constants.CREATED_AT]), 
                    file_name=file_doc[constants.FILE_NAME],
                ) 
                for file_doc in user_files
            ]
    
    def delete_file_service(self, user_id: str, file_id: str):
        file_record = self.file_repository.get_file(
            user_id=user_id,
            file_id=file_id,
        )

        if not file_record:
            raise ResourceNotFoundError(
                constants.FILE_NOT_FOUND,
                code=constants.FILE_NOT_FOUND,
            )
        try:
            self.file_repository.update_status(user_id=user_id, file_id=file_id, status=constants.DELETING)
            self.embedding_service.delete_embeddings(file_id)

            self.s3_service.delete_file(object_key=file_record[constants.OBJ_KEY])
            
            result = self.file_repository.delete_file(
                user_id=user_id,
                file_id=file_id,
            )

            if result.deleted_count == 0:
                raise ResourceNotFoundError(
                    constants.FILE_NOT_FOUND,
                    code=constants.FILE_NOT_FOUND,
                )
            logger.info("File deleted successfully | file_id=%s", file_id)
            return {
                constants.MSG: constants.FILE_DEL_SUC
            }

        except Exception as e:
            logger.exception("File deletion failed | file_id=%s", file_id)
            try:
                self.file_repository.update_status(
                    user_id=user_id,
                    file_id=file_id,
                    status=constants.DELETION_FAILED
                )
            except Exception as e:
                logger.exception("Failed to update file deletion status | file_id=%s", file_id)
                raise


    def get_thread_files(self, user_id: str, thread_id: str):
        thread_files = self.file_repository.get_thread_files(user_id, thread_id)
        if not thread_files:
            raise ResourceNotFoundError(
                constants.NO_FILES,
                code=constants.NO_FILES
            )
        return [
                CreateFileResponse(
                    file_id=file_doc[constants.FILE_ID], 
                    thread_id=file_doc[constants.THREAD_ID], 
                    created_at=str(file_doc[constants.CREATED_AT]), 
                    file_name=file_doc[constants.FILE_NAME],
                ) 
                for file_doc in thread_files
            ]


    def delete_admin_file_service(self, thread_id: str, file_id: str):
        file_record = self.file_repository.get_thread_file(
            thread_id=thread_id,
            file_id=file_id
        )

        if not file_record:
            raise ResourceNotFoundError(
                constants.FILE_NOT_FOUND,
                code=constants.FILE_NOT_FOUND,
            )

        return self.delete_file_service(
            user_id=file_record[constants.USER_ID],
            file_id=file_id
        )
