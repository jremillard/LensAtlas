"""Zoom camera adapter for an endoscope with its eyepiece lenses in front, 9 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d9, d14, d16
    1: (2.268, 3.325, 0.959, 6.402769),
    2: (3.403, 0.553, 2.597, 6.791949),
}


def rows(d6, d9, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (9.3736, 0.3976, 1.78472),  # 1
        (3.6115, 1.1486, 1.66672),
        (-8.3036, 3.5165, None),
        (6.0567, 0.6052, 1.72),
        (-6.0567, 0.4418, 1.78472),  # 5
        (0.0, d6, None),
        (-3.0094, 0.6627, 1.84666),
        (-1.6368, 0.3534, 1.62374),
        (3.8518, d9, None),
        (8.3623, 1.2193, 1.62041),  # 10
        (-5.9383, 0.0884, None),
        (4.063, 2.0808, 1.51633),
        (-4.063, 0.3534, 1.85026),
        (10.1966, d14, None),
        (0.0, 0.4418, 1.51633),  # 15
        (0.0, d16, None),  # 16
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
out["f_rear_1"] = focal_length(build(table[3:16]))
table = rows(*POSITIONS[2])
out["f_rear_2"] = focal_length(build(table[3:16]))
print(json.dumps(out))
