"""This module provides centralized handling of exceptions for estatjp
"""
from datetime import datetime

class estatjp_api_error(Exception):
    """Exception for when API request url is lacking a required 'appId=' string. Ref: <https://note.com/hafnium/n/nbb6179633a5e>
    
    Derives from built-in Exception class
    
    """
    internal_err_msg = "estatjp AppIDError"
    def __init__(self, *args, user_err_msg=None):
        """
        :param args: If provided, the first argument replaces internal_err_msg.

        :param user_err_msg: If provided, replaces default message.

        """
        if args:
            self.internal_err_msg = args[0]
            super().__init__(*args)
        else:
            super().__init__(self.internal_err_msg)

        if user_err_msg is not None:
            self.user_err_msg = user_err_msg
    
    def log_exception(self):
        exception_data = {
            "type": type(self).__name__,
            "message": self.internal_err_msg,
            "args": self.args[1:],
            "notes": self.get_notes(),
            "timestamp": datetime.now(datetime.timezone.utc).isoformat()
        }
        print(f"LOG_EXCEPTION: {exception_data}")

    def get_notes(self):
        """
        Function 'get_notes`

        :return: Concatenated list of notes added with the add_note() build-in function.

        """
        li = self.__dict__.get("__notes__")
        return ' '.join(li)

class AppIDError(estatjp_api_error):
    """
    AppIDError is raised when the API request query string lacks the 'appId=' string.
    """
    user_err_msg = "The API request url is lacking a required 'appId=' string."
    pass

class AppIDMissingError(estatjp_api_error):
    """
    AppIDMissingError is raised whe the API ID is missing from the .env file.
    """
    user_err_msg = "The API ID is missing from the .env file."
    pass

class DotenvError(estatjp_api_error):
    """
    DotenvError is raised when the environment variable file (.env) not found.
    """
    user_err_msg = "The environment variable file (.env) not found"
    pass

class TruncatedResultError(estatjp_api_error):
    """
    TruncatedResultError is raised when the API request query retrieves more cells than the 100,000-cell limit.
    """
    user_err_msg = "The API query retrieved more than the 100,000-cell limit. The response is truncated."
    pass

class EstatCSVError(estatjp_api_error):
    """
    EstatCSVError is raised when the CSV file received does not conform to specifications.
    """
    user_err_msg = "EstatCSVError: CSV file received does not conform to specifications"
    
class MissingVALUEError(estatjp_api_error):
    """
    MissingVALUEError is raised when the response content file is missing a line starting with the string 'VALUE'.
    """
    user_err_msg = "the response content file is missing a line starting with the string 'VALUE'."
    pass

class ValueError(estatjp_api_error):
    """
    ValueError can be raised by urllib.parse.
    """
    user_err_msg = "ValueError can be raised by urllib.parse."
    pass

class TypeError(estatjp_api_error):
    """
    TypeError can be raised by urllib.parse.urlencode.
    """
    user_err_msg = "TypeError can be raised by urllib.parse..urlencode."
    pass


class estatjp_python_error(Exception):
    """Exception for catch exceptions raised in Python calls
    
    Derives from built-in Exception class
    
    """
    internal_err_msg = "estatjp Python error"
    def __init__(self, *args, user_err_msg=None):
        """
        :param args: If provided, the first argument replaces internal_err_msg.

        :param user_err_msg: If provided, replaces default message.

        """
        if args:
            self.internal_err_msg = args[0]
            super().__init__(*args)
        else:
            super().__init__(self.internal_err_msg)

        if user_err_msg is not None:
            self.user_err_msg = user_err_msg
    
    def log_exception(self):
        exception_data = {
            "type": type(self).__name__,
            "message": self.internal_err_msg,
            "args": self.args[1:],
            "notes": self.get_notes(),
            "timestamp": datetime.now(datetime.timezone.utc).isoformat()
        }
        print(f"LOG_EXCEPTION: {exception_data}")

    def get_notes(self):
        """
        Function 'get_notes`

        :return: Concatenated list of notes added with the add_note() build-in function.

        """
        li = self.__dict__.get("__notes__")
        return ' '.join(li)


class ModuleImportError(estatjp_python_error):
    """
    ImportError 
    """
    user_err_msg = "Python module ImportError"
    pass

class ModuleNotFoundError(estatjp_python_error):
    """
    ModuleNotFoundError 
    """
    user_err_msg = "Python module ModuleNotFoundError"
    pass

class UnhandledPythonError(estatjp_python_error):
    """
    Undetermined exception raised by a Python function 
    """
    user_err_msg = "Python module undetermined error"
    pass


