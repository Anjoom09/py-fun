class Calculator:
    """
    Singleton Calculator instance performs basic calculations on numbers.

    Numbers can be given in various forms: as int, float, double or as string
    numbers, e.g. "123" or "1.600" or as Latin numbers "X", as single digit
    words: "three" (English, 3), "cinco" (Spanish, 5), "семь" (Russian, 7),
    "X" (Latin, 10) or "三" (Chinese, sān 3).

    See: https://sgra64.github.io/py-fun.github.io/src.calculator.html.
    """
    _numbers = {
        # English
        "zero": 0, "one": 1, "two": 2,
        "three": 3, "four": 4, "five": 5,
        "six": 6, "seven": 7, "eight": 8,
        "nine": 9, "ten": 10,

        # German
        "null": 0, "eins": 1, "zwei": 2,
        "drei": 3, "vier": 4, "fünf": 5,
        "fuenf": 5, "sechs": 6, "sieben": 7,
        "acht": 8, "neun": 9, "zehn": 10,

        # Spanish
        "cero": 0, "uno": 1, "dos": 2,
        "tres": 3, "cuatro": 4, "cinco": 5,
        "seis": 6, "siete": 7, "ocho": 8,
        "nueve": 9, "diez": 10,

        # Russian
        "ноль": 0, "один": 1, "два": 2,
        "три": 3, "четыре": 4, "пять": 5,
        "шесть": 6, "семь": 7, "восемь": 8,
        "девять": 9, "десять": 10,

        # Chinese
        "零": 0, "一": 1, "二": 2,
        "三": 3, "四": 4, "五": 5,
        "六": 6, "七": 7, "八": 8,
        "九": 9, "十": 10,

        # Roman numerals
        "i": 1, "ii": 2, "iii": 3,
        "iv": 4, "v": 5, "vi": 6,
        "vii": 7, "viii": 8, "ix": 9,
        "x": 10
    }
    def _convert(self, value):

        if value is None:
            return 0

        if isinstance(value, (int, float)):
            return value

        if isinstance(value, str):
            value = value.strip().lower()

            if value in self._numbers:
                return self._numbers[value]

            try:
                return int(value)

            except ValueError:
                try:
                    return float(value)

                except ValueError:
                    return 0

        return 0
    def add(_self, a, b):
        """
        Add two numbers.

        Args:
            a: the base number.
            b: the number to add.

        Returns:
            The sum of both numbers.

        Raises:
            ValueError: If an input number is not valid or not understood.
        """
        return _self._convert(a) + _self._convert(b)
    
    def sub(_self, a, b):
        """
        Subtract two numbers.

        Args:
            a: the base number.
            b: the number to subtract.

        Returns:
            The subtration of both numbers.

        Raises:
            ValueError: If an input number is not valid or not understood.
        """
        return _self._convert(a) - _self._convert(b)
    
    def mul(_self, a, b):
        """
        Multiply two numbers.

        Args:
            a: the base number.
            b: the number to multiply.

        Returns:
            The product of both numbers.

        Raises:
            ValueError: If an input number is not valid or not understood.
        """
        return _self._convert(a) * _self._convert(b)
    
    def div(_self, a, b):
        """
        Divide two numbers.

        Args:
            a: the base number.
            b: the number to divide.

        Returns:
            The division of both numbers.

        Raises:
            ValueError: If an input number is not valid or not understood.
            ZeroDivisionError: If a division by 0 is attempted.
        """
        a = _self._convert(a)
        b = _self._convert(b)

        if b == 0:
           return float("inf")

        return a / b
    
    def factorize(_self, n):
        """
        Factorize number into prime factors.

        Args:
            n: the number to factorize into prime factors.

        Returns:
            The list of prime factors.

        Raises:
            ValueError: If an input number is not valid, not understood or negative.
        """
        n = _self._convert(n)

        if n < 0 or int(n) != n:
            raise ValueError("Expected a non-negative integer")

        n = int(n)

        factors = []
        divisor = 2

        while divisor * divisor <= n:

            while n % divisor == 0:
                factors.append(divisor)
                n = n // divisor

            divisor += 1

        if n > 1:
            factors.append(n)

        return factors

    _instance = None

    def __init__(self):
        pass

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)

        return cls._instance
    

    # Singleton pattern by overloading the new operator, see
    # https://stackoverflow.com/questions/31875/is-there-a-simple-elegant-way-to-define-singletons
