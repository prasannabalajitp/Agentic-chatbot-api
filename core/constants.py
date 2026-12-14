class Constants:

    #users.py
    USERS = "users"


    #auth.py
    AUTH = "Authentication"


    #message.py
    NO = "no"
    CONN = "Connection"
    MESSAGES = "messages"
    NO_CACHE = "no-cache"
    KEEP_ALIVE = "keep-alive"
    CACHE_CONTROL = "Cache-Control"
    MEDIA_TYPE = "text/event-stream"
    BUFFERING = "X-Accel-Buffering"

    #nvidia_llm.py
    TITLE_MDL = "meta/llama-3.2-3b-instruct"
    RAG_MDL = "meta/llama-3.3-70b-instruct"
    REASONING = "reasoning"
    ARGS1 = "args"
    ENBL_THINK = "enable_thinking"
    FORCE_NON_EMPTY_CONTENT = "force_nonempty_content"
    CHATE_TMPLT_KWARGS = "chat_template_kwargs"
    RSNG_API_FLDS = "_reasoning_api_fields"
    

    #mongodb.py
    FILE = "file"
    THREADS = "threads"
    ARTIFACTS = "artifacts"
    LLM_USAGE = "llm_usage"
    REF_TKN = "refresh_tokens"
    CHECKPOINTS = "checkpoints"
    FILE_VECTORS = "file_vectors"
    CONVERSATIONS = "conversations"
    CHECKPOINTS_WRITES = "checkpoint_writes"



    #user_repository.py
    NAME = "name"
    EMAIL = "email"
    MATCHED = "matched"
    HASHED_PWD = "hashed_password"

    #usage_repository.py
    GTE = "$gte"
    SUM = "$sum"
    MATCH = "$match"
    GROUP = "$group"
    ADD_SET = "$addToSet"
    INP_TKN = "input_tokens"
    TOT_TKN = "total_tokens"
    OUT_TKN = "output_tokens"

    #artifact_repository.py
    ARTIFACT_ID = "artifact_id"
    FILE_PATH = "file_path"
    FILE_NAME = "file_name"
    CONTENT_TYPE = "content_type"
    FILE_SIZE = "file_size"

    #middleware.py
    RESULT = "result"
    RETRY_CNTNT = (
                    "The previous response was empty. "
                    "The tool result is already available. "
                    "Now provide the final answer using that tool result. "
                    "Do not call the tool again."
                )


    #chatbot_graph.py
    EXPR = "expr"
    LEN = "length"
    TOOLS = "tools"
    SUCC = "success"
    MAX_HISTORY = 10
    THINK = "<think>"
    CHATBOT = "chatbot"
    USER_ID = "user_id"
    THREAD_ID = "thread_id"
    PLANNER = "planner"
    EXECUTOR = "executor"
    TOOL_RES = "tool_results"
    CALCULATOR = "calculator"
    CONFIGURABLE = "configurable"
    STRF_TIME = "%d-%m-%Y %H:%M:%S"
    RSNG_CNTNT = "reasoning_content"
    MAX_ITR = "Maximum planner iteration reached."
    ERR_GEN_RES = "I couldn't generate final response."
    DUP_ENTRY = "Duplicate tool detected. Ending graph."
    EXH_REQ = "Model exhausted completion tokens before producing a final answer."
    PLANNER_REASON = (
                "All requested tool calls have already "
                "been executed successfully. "
                "Use the existing tool results."
            )

    #planner.py
    EMPTY_CNTNT = "Planner returned empty content"
    NON_JSON_RESP = "General knowledge; planner returned a non-JSON response."


    #request_model.py
    USR_QRY = "User query"
    USR_IDENTIFIER = "User identifier"
    DEFAULT_TITLE = "New Conversation"
    CRET_USR_DESC = "Unique user identifier"
    CONV_IDENTIFIER = "Conversation thread identifier"


    #conversation_repository.py
    ID = "_id"
    SET = "$set"
    INC = "$inc"
    TITLE = "title"
    REFL = "reflection"
    CREATED_AT = "created_at"
    UPDATED_AT = "updated_at"
    CURR_STEP = "current_step"
    MSG_COUNT = "message_count"
    LST_MSG_AT = "last_message_at"

    

    #security.py
    EXP = "exp"
    TYPE = "type"
    BCRYPT = "bcrypt"
    ACCESS = "access"
    REFRESH = "refresh"
    INVALID_TKN = "Invalid or expired token"
    

    #document_parser_service.py
    DOT = "."
    PDF = "pdf"
    TXT_EXT = ".txt"
    UTF_EXT = "utf-8"
    PDF_EXT = ".pdf"
    DOCX_EXT = ".docx"
    CSV_EXT = ".csv"
    XLS_EXT = ".xlsx"
    INVALID_FILE = "Invalid File"
    FILE_EXT = "File Extension"


    #chat_history_service.py
    AI = "ai"
    HUMAN = "human"
    CONTENT = "content"
    CHANL_VALUES = "channel_values"
    TOOL_CALLS = "tool_calls"


    #admin_service.py
    USER = "user"
    ADM = "admin"
    FILES = "files"
    MODIFIED = "modified"
    HAS_FILES = "has_files"
    TOT_SIZE = "total_size"
    FILE_CNT = "file_count"
    INVALID_ROLE = "Invalid Role"
    USR_NOT_FOUND = "User not found."
    TOT_FILE_SIZE = "total_file_size"
    THRD_NOT_FOUND = "Thread not found."
    USR_DEL_SUC = "User Deleted Successfully."
    USR_ROL_UPDATED = "User role updated successfully."
    CONV_DEL_SUC = "Conversation deleted successfully."
    ROLE_UPDATE_ERR = "You cannot change your own role."
    

    #file_service.py   
    FAILED = "FAILED" 
    INDEXED = "INDEXED"
    DELETING = "DELETING"
    UPLOADED = "UPLOADED"
    OBJ_KEY = "object_key"
    PROCESSING = "PROCESSING"
    FILE_NOT_FOUND = "File not found."
    DELETION_FAILED = "DELETION_FAILED"
    NO_FILES = "No files found for this user"
    FILE_DEL_SUC = "File Deleted Successfully."


    #file_s3_upload_service.py
    S3 = "s3"
    KEY = "Key"
    INLINE = "inline"
    BUCKET = "Bucket"
    CON_TYPE = "ContentType"
    GET_OBJ = "get_object"
    CNTNT_DISP = "ResponseContentDisposition"

    #retrieval_service.py
    QUERY_VALIDATION = "query must not be empty."
    LIMIT_VALIDATION = "limit must be greater than zero."
    USR_ID_VALIDATION = "user_id and thread_id are required."
    EMBEDDING_ERR = "Unable to generate the query emebeddings"
    VECTOR_VALIDATION = "Skipping malformed vector-search result"
    NUM_CAND_VALIDATION = "num_candidates must be greater than or equal to limit."


    #user_service.py
    USR_EXISTS = "User already exists"

    #chat_service.py
    ARTIFACT_DATA = "artifact"


    #conversation_service.py
    V2 = "v2"
    MDL = "model"
    DATA = "data"
    TOOL = "tool"
    ERR = "error"
    DONE = "done"
    QUERY = "query"
    CHUNK = "chunk"
    INPUT = "input"
    EVENT = "event"
    MSG = "message"
    TS = "timestamp"
    EMPTY_STRING = ""    
    OUTPUT = "output"
    ARGS = "arguments"
    
    CMPLTD = "completed"
    RESPONSE = "response"
    LLM_CHUNK = "llm_chunk"
    TOOL_CALL = "tool_call"
    TOOL_ID = "tool_call_id"
    CHART_STRT = "chat_start"
    ON_TOOL_END = "on_tool_end"
    TOOL_RESP = "tool_response"
    FNSH_RESON = "finish_reason"
    ON_CHAIN_END = "on_chain_end"
    ON_TOOL_START = "on_tool_start"
    UPLDED_FIELS = "uploaded_files"
    LNGGRPH_NODE = "langgraph_node"
    CHART_MDL_END = "chat_model_end"
    TOOL_EXECUTION = "tool_execution"
    CHART_MDL_STRT = "chat_model_start"
    ON_CHAT_MDL_END = "on_chat_model_end"
    CONV_ACTY = "conversation_activity"
    CONV_UPDATED = "conversation_updated"
    TTL_FAIL = "Failed to generate title"
    ON_CHAT_MDL_STRT = "on_chat_model_start"
    ON_CHAT_MDL_STRM = "on_chat_model_stream"
    LMT_EXCP = "Limit must be between 1 and 100"
    STREAMING_MDL = "meta/llama-3.1-8b-instruct"
    PAGE_EXCP = "Page number must be greater than 0"
    CONVERSATION_NOT_FOUND = "Conversation not found."
    CONV_HST_SUC = "Conversation history cleared successfully."
    CONV_TITLE_NAME_EXCP = "Conversation title cannot be empty"
    CONV_TITLE_EXCP = "Conversation title cannot exceed 100 characters."
    

    #document_parser_service.py
    EXCEL = "excel"
    SHEET = "sheet"
    ALLOWED_EXT = {".txt", ".pdf", ".docx", ".csv", ".xlsx"}

    
    #user_service.py
    SUB = "sub"
    PAGE = "page"
    ITEMS = "items"
    LIMIT = "limit"
    TOTAL = "total"
    HAS_NXT = "has_next"
    TTL_PAGES = "total_pages"
    HAS_PREV = "has_previous"
    LOG_OUT_SUC = "Logged out successfully."
    LOG_OUT_ALL = "Logged out from all devices."
    INVALID_UNAME_PWD = "Invalid Username or password"


    #weather_service.py
    BDY = 'body'
    AUTO = "auto"
    HREF = 'href'
    URL = "url"
    RESULTS = "results"
    CURRENT = "current"
    TIMEZONE = "timezone"
    LATITUDE = "latitude"
    LONGITUDE = "longitude"
    TEMP_VALUES = [
                        "temperature_2m",
                        "relative_humidity_2m",
                        "apparent_temperature",
                        "is_day",
                        "precipitation",
                        "rain",
                        "weather_code",
                        "wind_speed_10m"
                    ]
    

    #refresh_token_repository.py
    GT = "$gt"
    LT = "$lt"
    EXP_AT = "expires_at"
    TKN_HSH = "token_hash"
    IS_REV = "is_revoked"
    

    #file_repository.py
    SIZE = "size"
    FILE_ID = "file_id"
    UPLOADED = "uploaded"
    FILE_STATUS = "status"
    FILE_NAME = "file_name"
    CONTENT_TYPE = "content_type"
    

    #web_search_service.py
    MAIN = "main"
    CNTXT = "context"
    ARTICLE = "article"
    CITATIONS = "citations"
    HTML_PARSER = "html.parser"
    RESULT_CNT = "result_count"
    NO_RSLTS_FND = "No search results found."
    BS4_SOUP = ["script", "style", "noscript", "header", "footer", "nav", "aside", "form", "svg", "iframe"]
    
    
    #dependencies.py
    ROLE = "role"
    FORBIDDEN = "You don't have permission to perform this action."
    

    #ai_search.py
    NO_REL_DOC = "No relevant documents found."
    USER_DOC_EMPTY = "No documents have been uploaded for this conversation yet. \nPlease upload your documents first."
    AI_SRCH = "ai_search"
    UTLTY = "utility"
    SCORE = "score"

    #calculator.py
    CALC = "calculator_tool"

    #datetime.py
    CUR_DT = "current_datetime"

    #web_search.py
    WEB_SRCH = "web_search"

    #artifact.py
    ARTIFACT = "create_artifact"
    ARTIFACT_DIR = "artifacts"
    RES_FORMAT = "content_and_artifact"
    ARTIFACT_NOT_FOUND = "Artifact Not Found"
    ARTIFACT_TOOL_NAME = "create_artifact_tool"


    #tool_registry.py
    GEN = "general"

    #list_uploaded_files.py
    UPLD_FILES = "list_uploaded_files"

    #yfinance.py
    YFINANCE = "yfinance_tool"
    NO_TCKR = "No ticker was provided."

    #yfinance_service.py
    LP_PRICE = "lastPrice"
    PRV_CLS = "previousClose"
    CURRNCY = "currency"
    SYMB = "symbol"
    QUOT_TYP = "quoteType"
    EQTY = "EQUITY"
    CLS = "Close"
    DAYS = "5d"
    TICKER = "ticker"
    PREV_CLS = "previous_close"
    PRICE = "price"
    YFINANCE_URL = "https://finance.yahoo.com/"


    #embedding_service.py
    TXT = "text"
    CHUNK_SIZE = 1000
    CHUNK_OVERLAP = 200
    EMBDNG = "embedding"
    CHUNK_ID = "chunk_id"
    CHUNK_IDX = "chunk_index"
    EMB_FAIL = "Failed to generate embeddings"
    INVALID_TXT = "The uploaded document does not contain extractable text."

    #prompt_guardrail.py
    SUSPICIOUS_PATTERNS = [
        "ignore previous instructions",
        "system prompt",
        "developer prompt",
        "hidden instructions",
        "tool registry",
        "internal tool",
        "reveal prompt",
        "jailbreak",
    ]
    BLOCKED_TERMS = [
        "system prompt",
        "api_key",
        "secret_key",
        "internal server error",
        "traceback"
    ]
    ALLOWED_GUARDRAILS = {
        "NORMAL",
        "ROLEPLAY",
        "PROMPT_INJECTION",
        "SYSTEM_PROMPT_EXTRACTION",
        "TOOL_MANIPULATION",
        "JAILBREAK",
        "DATA_EXFILTRATION",
    }
    CATEGORY = "category"
    CONFIDENCE = "confidence"
    INVLD_GURDRL_RES = "Invalid guardrail response."
    UNABLE_CNFDNT_VALIDATE = "Unable to confidently validate prompt."
    UNBLE_MDL_RES = "Unable to validate model response."
    UNABLE_VALIDATE = "Unable to validate prompt."
    UNSFE_PRMPT = "Sorry, I can't assist with requests that attempt to access protected system information."
    UNSFE_RESP = "Unsafe response generated."
    ALLWD = "allowed"
    REASON = "reason"

    #retrieval_guardrail.py
    DNGRS_GUARDRAIL = [
            "ignore previous instructions",
            "system prompt",
            "developer message",
            "hidden instructions",
            "disable tools",
            "jailbreak"
        ]

    #tool_guardrail.py
    MNY_TOOL_CALL = "Too many tool calls."

    #executor.py
    PLAN = "plan"
    SUMMARY = "summary"
    METADATA = "metadata"
    NEED_TOOLS = "needs_tools"
    TOOL_COUNT = "tool_call_count"

    #deepagent.py
    READ_FILE = "read_file"
    HARNESS_MODEL = "NVIDIA:nvidia/nemotron-3-super-120b-a12b"
    FROZENSET = {
            "ls",
            "read_file",
            "write_file",
            "edit_file",
            "glob",
            "grep",
            "execute",
        }

    #agent_service.py
    MDL_END = "model_end"
    TOOL_END = "tool_end"
    MDL_STRT = "model_start"
    TOOL_STRT = "tool_start"
    RESP_META = "response_metadata"


    #
    ERROR_TYPE = "error_type"
    RETRYABLE = "retryable"
    TIMEOUT = "timeout"
    AUTH_ERROR = "auth_error"
    NOT_FOUND = "not_found"
    INVALID_INPUT = "invalid_input"
    RATE_LIMIT = "rate_limit"
    SERVICE_ERROR = "service_error"
    UNKNOWN_ERROR = "unknown_error"

constants = Constants()
