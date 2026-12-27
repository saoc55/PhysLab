import pytest

from physlab.physics.world import World
from physlab.sim.scenario import Scenario


class SubScenario(Scenario):
    def parameters(self):
        parameters = []
        return parameters

    def build(self, values):
        world = World()
        return world


# --- AC3 ---
def test_abstract_scenario():
    with pytest.raises(TypeError, match="abstract"):
        Scenario()


def test_scenario_defaults():
    sc = SubScenario()
    world = sc.build({})

    assert not sc.is_finished(world)
    assert sc.view_bounds({}) == (-1, -1, 20, 12)
    assert sc.readouts(world) == []
