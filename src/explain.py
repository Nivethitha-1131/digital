def explain_result(label, confidence, defect_signals):
    if label == "GOOD":
        return (
            "The package appears structurally intact. "
            "No visible seal damage, surface distortion, or material irregularities "
            "were detected. This package meets quality standards."
        )

    reasons = []

    if defect_signals.get("seal_blur"):
        reasons.append(
            "the sealing region appears blurred or weak, which may lead to leakage "
            "or contamination during storage"
        )

    if defect_signals.get("edge_damage"):
        reasons.append(
            "irregular edge patterns suggest possible physical stress or mishandling"
        )

    if defect_signals.get("surface_irregularity"):
        reasons.append(
            "non-uniform surface texture indicates deformation or compression damage"
        )

    if not reasons:
        reasons.append(
            "subtle structural anomalies that deviate from normal packaging patterns"
        )

    explanation = (
        "The package is classified as defective because "
        + " and ".join(reasons)
        + f". The AI model is {confidence*100:.1f}% confident in this assessment."
    )

    return explanation
