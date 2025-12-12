def validate_phone_number(number: str) -> dict[str, bool | dict[str, bool]] | dict[str, str | dict[str, bool] | bool]:
    if len(number) !=6 or not number.isdigit():
        return{
            "isValid": False,
            "rules":{
                "hasNonZeroDigits": False,
                "sumFirstEqualIsLast": False,
                "sumEqualOddIsEven": False
            }
        }

    digits = [int(d) for d in number]
    has_non_zero =any(d !=0 for d in digits)

    sum_first= digits[0] + digits[1] + digits[2]
    sum_last = digits[3] + digits[4] + digits[5]
    sum_first_equals_last =(sum_first ==sum_last)

    sum_even = digits[0] + digits[2] + digits[4]
    sum_odd =digits[1] + digits[3] + digits[5]
    sum_odd_equals_even = (sum_odd ==sum_even)

    is_Valid =  has_non_zero and sum_first_equals_last and sum_odd_equals_even

    return{
        "number": number,
        "rules":{
            "hasNonZeroDigits": has_non_zero,
            "sumFirstEqualIsLast": sum_first_equals_last,
            "sumEqualOddIsEven": sum_odd_equals_even
        },
        "isValid": is_Valid
    }