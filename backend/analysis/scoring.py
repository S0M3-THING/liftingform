def clamp(
    value,
    minimum=0,
    maximum=100
):

    return max(
        minimum,
        min(maximum, value)
    )


def weighted_score(
    metrics,
    weights
):

    total = 0
    total_weight = 0

    for metric, weight in weights.items():

        # Missing measurements contribute neither a score nor a denominator weight.
        # This keeps an unavailable view from acting like a zero-valued measurement.
        if metric not in metrics:
            continue

        total += (
            metrics[metric]
            * weight
        )

        total_weight += weight

    # No contributing weight means there is no weighted average to compute.
    if total_weight == 0:
        return 0

    # Normalize by observed weights before enforcing the 0–100 score range.
    return clamp(
        total / total_weight
    )