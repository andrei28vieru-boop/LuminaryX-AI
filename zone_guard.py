from dataclasses import dataclass

ALLOWED_ZONES = {"cabin", "navigation", "telemetry", "system"}
BLOCKED_KEYWORDS = {"override_safety", "disable_guard", "force_stop_high_speed"}
CONFIRM_KEYWORDS = {"reset", "route_change", "mode_switch"}


@dataclass
class GuardResult:
    status: str
    reason: str


def evaluate_zone(zone: str, action: str) -> GuardResult:
    # Normalize inputs so casing or extra spaces do not bypass rules.
    z = zone.strip().lower()
    a = action.strip().lower()

    if z not in ALLOWED_ZONES:
        return GuardResult("BLOCK", f"Zone '{zone}' is not recognized.")
    if any(keyword in a for keyword in BLOCKED_KEYWORDS):
        return GuardResult("BLOCK", "Action blocked by safety guardrail.")
    if any(keyword in a for keyword in CONFIRM_KEYWORDS):
        return GuardResult("CONFIRM", "Action requires user confirmation.")
    return GuardResult("ALLOW", "Action permitted in selected zone.")


if __name__ == "__main__":
    print(evaluate_zone("cabin", "set_temp_21"))
    print(evaluate_zone("navigation", "route_change"))
    print(evaluate_zone("system", "disable_guard"))
