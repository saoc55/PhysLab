import pytest

from physlab.sim.scenarios.free_fall_drag import FreeFallDragScenario


def test_view_bounds():
    scenario = FreeFallDragScenario()
    values = scenario.default_values()
    values["height"] = 3000

    assert scenario.view_bounds(values) == pytest.approx((-300, -150, 300, 3150))


def test_readouts():
    scenario = FreeFallDragScenario()
    world = scenario.build(scenario.default_values())

    assert scenario.readouts(world) == [
        ("terminal velocity", "58.376 m/s"),
        ("speed / v_t", "0.000 %"),
    ]
