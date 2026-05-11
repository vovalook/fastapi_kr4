class CustomExceptionA(Exception):
    def __init__(self, detail: str):
        self.detail = detail


class CustomExceptionB(Exception):
    def __init__(self, detail: str):
        self.detail = detail
