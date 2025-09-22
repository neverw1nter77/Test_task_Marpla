class OTPChecker:
    def validate_code(self, code: str, expected: str) -> bool:
        """
        Валидация OTP кода: 6 цифр и совпадение с expected.
        """
        if len(code) != 6:
            return False

        if not code.isdigit():
            return False

        return code == expected