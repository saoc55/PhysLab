import pytest

from physlab.sim.parameters import Parameter


# --- AC1 ---
@pytest.mark.parametrize(
    "key, label, unit, minimum, maximum, default, step, kind",
    [
        ("v0", "Launch speed", "m/s", 0, 50, 20, 0.5, "slider"),
        ("v0", "Launch speed", "m/s", 0, 50, 20, 0.5, "toggle"),
    ],
)
def test_parameter_validation_pos(
    key, label, unit, minimum, maximum, default, step, kind
):
    Parameter(
        key=key,
        label=label,
        unit=unit,
        minimum=minimum,
        maximum=maximum,
        default=default,
        step=step,
        kind=kind,
    )


@pytest.mark.parametrize(
    "key, label, unit, minimum, maximum, default, step, kind",
    [
        ("v0", "Launch speed", "m/s", 0, 50, 51, 0.5, "slider"),
        ("v0", "Launch speed", "m/s", 0, 50, -1, 0.5, "slider"),
        ("v0", "Launch speed", "m/s", 0, 50, 20, 0, "slider"),
        ("v0", "Launch speed", "m/s", 0, 50, 20, -0.5, "slider"),
        ("v0", "Launch speed", "m/s", 0, 50, 20, 0.5, "switch"),
        ("v0", "Launch speed", "m/s", 0, 50, 20, 0.5, "Slider"),
    ],
)
def test_parameter_validation_neg(
    key, label, unit, minimum, maximum, default, step, kind
):
    with pytest.raises(ValueError):
        Parameter(
            key=key,
            label=label,
            unit=unit,
            minimum=minimum,
            maximum=maximum,
            default=default,
            step=step,
            kind=kind,
        )


# --- AC2 ---
@pytest.mark.parametrize(
    "val, expected", [(999, 50), (-5, 0), (12.5, 12.5), (0, 0), (50, 50)]
)
def test_clamp_sets_correct_values(val, expected):
    parameter = Parameter(
        key="v0",
        label="Launch speed",
        unit="m/s",
        minimum=0,
        maximum=50,
        default=20,
        step=0.5,
        kind="slider",
    )
    assert parameter.clamp(val) == expected
