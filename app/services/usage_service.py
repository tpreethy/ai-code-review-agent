from decimal import Decimal

INPUT_PRICE_PER_MILLION = Decimal("2.00")
OUTPUT_PRICE_PER_MILLION = Decimal("10.00")
TOKENS_PER_MILLION = Decimal("1000000")


def calculate_cost(input_tokens: int, output_tokens: int) -> Decimal:

    input_cost = (input_tokens * INPUT_PRICE_PER_MILLION) / TOKENS_PER_MILLION

    output_cost = (output_tokens * OUTPUT_PRICE_PER_MILLION) / TOKENS_PER_MILLION

    return input_cost + output_cost
