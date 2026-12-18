import tomllib

from daq_config_server.models import ConfigModel


class WaitForBeamParameters(ConfigModel):
    time_before_alert_s: int
    wait_after_beam_return_s: int


class BeamlineParameters(ConfigModel):
    blower_mounted: bool
    cobra_mounted: bool
    wait_for_beam_params: WaitForBeamParameters

    @classmethod
    def from_toml(cls, contents: str) -> "BeamlineParameters":
        return cls.model_validate(tomllib.loads(contents))
