"""Zoom camera adapter for an endoscope with its eyepiece lenses in front, 12 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.097  # no value depends on it

POSITIONS = {  # d12, d15, d20, d22
    1: (2.268, 3.325, 0.959, 6.219548),
    2: (3.403, 0.553, 2.597, 6.027111),
}


def rows(d12, d15, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-26.8153, 0.4418, 1.51823),  # 1
        (-1.4579, 0.1369, None),
        (2.519, 0.486, 1.6223),
        (-2.519, 0.243, None),
        (-3.1901, 0.3932, 1.74),  # 5
        (1.062, 0.804, 1.53256),
        (-4.2432, 1.047, None),
        (-8.2833, 0.6538, 1.53256),
        (-2.4748, 2.0984, None),
        (6.0567, 0.6052, 1.72),  # 10
        (-6.0567, 0.4418, 1.78472),
        (0.0, d12, None),
        (-3.0094, 0.6627, 1.84666),
        (-1.6368, 0.3534, 1.62374),
        (3.8518, d15, None),  # 15
        (8.3623, 1.2193, 1.62041),
        (-5.9383, 0.0884, None),
        (4.063, 2.0808, 1.51633),
        (-4.063, 0.3534, 1.85026),
        (10.1966, d20, None),  # 20
        (0.0, 0.4418, 1.51633),
        (0.0, d22, None),  # 22
    ]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
table = rows(*POSITIONS[1])
out["f_rear_1"] = focal_length(build(table[9:22]))
table = rows(*POSITIONS[2])
out["f_rear_2"] = focal_length(build(table[9:22]))
print(json.dumps(out))
