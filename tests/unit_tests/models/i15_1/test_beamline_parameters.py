from daq_config_server.models.i15_1.beamline_parameters import (
    BeamlineParameters,
    WaitForBeamParameters,
)

from .conftest import TestI151DataPaths


def test_beamline_parameters_toml_read_correctly():
    with open(TestI151DataPaths.BEAMLINE_PARAMETERS) as f:
        contents = f.read()

    expected = BeamlineParameters(
        blower_mounted=True,
        cobra_mounted=False,
        wait_for_beam_params=WaitForBeamParameters(
            time_before_alert_s=60, wait_after_beam_return_s=300
        ),
    )

    result = BeamlineParameters.from_toml(contents)

    assert result == expected
