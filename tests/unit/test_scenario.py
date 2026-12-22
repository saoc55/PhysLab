import pytest

from physlab.sim.scenario import Scenario


#----------------------------------------------------------------AC3-----------------------------------------------------------------
def test_abstract_scenario():
    with pytest.raises(TypeError, match="abstract") :
        Scenario()

