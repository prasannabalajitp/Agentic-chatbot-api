from fastapi import HTTPException

from models.response_model import UserResponse, AdminUserResponse
from repository.user_repository import UserRepository
from repository.conversation_repository import ConversationRepository
from repository.refresh_token_repository import RefreshTokenRepository
from repository.file_repository import FileRepository

from core.constants import constants
from exceptions.application import ResourceNotFoundError, ValidationError


class AdminService:

    def __init__(self, user_repository: UserRepository, conversation_repository: ConversationRepository, refreshtoken_repository: RefreshTokenRepository, file_repository: FileRepository):
        self.user_repository = user_repository
        self.conversation_repository = conversation_repository
        self.refresh_tkn_repository = refreshtoken_repository
        self.file_repository = file_repository

    
    def get_all_users(self):
        users = self.user_repository.get_all_users()
        return [AdminUserResponse(user_id=user[constants.USER_ID], name=user[constants.NAME], email=user[constants.EMAIL], role=user[constants.ROLE], created_at=str(user[constants.CREATED_AT]))for user in users]
    
    
    def get_user(self, user_id: str):
        user = self.user_repository.get_user(user_id)
        if not user:
            raise HTTPException(status_code=404, detail=constants.USR_NOT_FOUND)
        return UserResponse(user_id=user[constants.USER_ID], name=user[constants.NAME], email=user[constants.EMAIL], created_at=str(user[constants.CREATED_AT]))
    
    def update_role(self, user_id: str, role: str, current_user_id: str):

        if user_id == current_user_id:
            raise HTTPException(
                status_code=400,
                detail=constants.ROLE_UPDATE_ERR
            )
        
        if not self.user_repository.user_exists(user_id):
            raise ResourceNotFoundError(
                constants.USR_NOT_FOUND,
                code=constants.USR_NOT_FOUND
            )
        
        if role not in [constants.USER, constants.ADM]:
            raise HTTPException(
                status_code=400,
                detail=constants.INVALID_ROLE
            )
        
        result = self.user_repository.update_role(user_id, role)
        if result[constants.MODIFIED] == 0:
            return {
            constants.MSG: f"User already has the '{role}' role."
        }

        return {
            constants.MSG: constants.USR_ROL_UPDATED,
            constants.USER_ID: user_id,
            constants.ROLE: role
        }
    
    def delete_user(self, user_id: str):
        if not self.user_repository.user_exists(user_id):
            raise ResourceNotFoundError(
                constants.USR_NOT_FOUND,
                code=constants.USR_NOT_FOUND
            )
        
        self.refresh_tkn_repository.revoke_all_refresh_tokens(user_id)
        self.conversation_repository.delete_user_threads(user_id)
        self.user_repository.delete_user(user_id)
        return {
            constants.MSG: constants.USR_DEL_SUC
        }

    def get_conversation_files(self, thread_id: str):
        conversation = self.conversation_repository.get_thread(thread_id)
        if not conversation:
            raise ResourceNotFoundError(
                constants.THRD_NOT_FOUND,
                code=constants.THRD_NOT_FOUND,
            )

        files = self.file_repository.get_admin_thread_files(thread_id)

        return {
            constants.THREAD_ID: thread_id,
            constants.FILES: [
                {
                    constants.FILE_ID: file[constants.FILE_ID],
                    constants.FILE_NAME: file[constants.FILE_NAME],
                    constants.SIZE: file[constants.SIZE],
                    constants.FILE_STATUS: file[constants.FILE_STATUS],
                    constants.CREATED_AT: file[constants.CREATED_AT].isoformat(),
                }
                for file in files
            ],
        }
    
    def get_all_conversations(self):
        conversations = self.conversation_repository.get_all_threads()
        file_summaries = self.file_repository.get_thread_file_summary()

        file_summary_map = {
            (
                item[constants.ID][constants.USER_ID],
                item[constants.ID][constants.THREAD_ID],
            ): item
            for item in file_summaries
        }

        for conversation in conversations:
            key = (
                conversation[constants.USER_ID],
                conversation[constants.THREAD_ID],
            )

            summary = file_summary_map.get(key)

            conversation[constants.HAS_FILES] = summary is not None
            conversation[constants.FILE_CNT] = summary[constants.FILE_CNT] if summary else 0
            conversation[constants.TOT_FILE_SIZE] = summary[constants.TOT_SIZE] if summary else 0

        return conversations
    
    def delete_conversation(self, thread_id: str):
        if not self.conversation_repository.get_thread(thread_id):
            raise ResourceNotFoundError(
                constants.THRD_NOT_FOUND,
                code=constants.THRD_NOT_FOUND
            )
        
        self.conversation_repository.delete_thread(thread_id)

        return {
            constants.MSG: constants.CONV_DEL_SUC
        }
