from dataclasses import dataclass


@dataclass(frozen=True)
class QuoteResult:
    source_amount: float
    source_asset: str
    dest_asset: str
    mid_rate: float
    effective_rate: float
    fee_amount: float
    dest_amount: float


def compute_quote(
    amount: float,
    source_asset: str,
    dest_asset: str,
    mid_rate: float,
    spread_bps: float = 40.0,
    fixed_fee: float = 0.0,
) -> QuoteResult:
    if amount <= 0 or mid_rate <= 0:
        raise ValueError("amount and mid_rate must be positive")
    if spread_bps < 0 or spread_bps >= 10000:
        raise ValueError("spread_bps out of range")
    if fixed_fee < 0 or fixed_fee >= amount:
        raise ValueError("fixed_fee must be in [0, amount)")
    net_source = amount - fixed_fee
    effective_rate = mid_rate * (1.0 - spread_bps / 10000.0)
    dest_amount = round(net_source * effective_rate, 4)
    return QuoteResult(
        source_amount=amount,
        source_asset=source_asset.upper(),
        dest_asset=dest_asset.upper(),
        mid_rate=mid_rate,
        effective_rate=round(effective_rate, 6),
        fee_amount=round(fixed_fee, 4),
        dest_amount=dest_amount,
    )
