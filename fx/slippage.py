def is_within_slippage(expected_dest: float, actual_dest: float, max_bps: float = 100.0) -> bool:
    if expected_dest <= 0:
        raise ValueError("expected_dest must be positive")
    if actual_dest >= expected_dest:
        return True
    drop_bps = ((expected_dest - actual_dest) / expected_dest) * 10000.0
    return drop_bps <= max_bps
