"""Zoom lens, 7 elements, 1 to 1.6191 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d14
    1: (0.777, 1.293),
    2: (0.034, 1.737727),
}


def rows(d6, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (1.5837, 0.069, 1.726),  # 1
        (0.5654, 0.31, None),
        (-1.4697, 0.067, 1.72916),
        (2.8766, 0.005, None),
        (1.2186, 0.19, 1.60729),  # 5
        (-1.7873, d6, None),
        (1.3587, 0.279, 1.60729),
        (-1.8865, 0.014, None),
        (0.6446, 0.101, 1.61484),
        (2.3631, 0.107, None),  # 10
        (-2.1009, 0.1837, 1.80518),
        (0.6389, 0.086, None),
        (-78.4331, 0.077, 1.59551),
        (-0.7442, d14, None),  # 14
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["f_II"] = focal_length(build(table[6:14]))
print(json.dumps(out))
