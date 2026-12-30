"""Zoom lens, 7 elements, 36 to 68.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14
    1: (36.36, 42.26519),
    2: (0.809, 63.01316),
}


def rows(d6, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (41.6846, 2.1, 1.63854),  # 1
        (22.5467, 8.424, None),
        (-428.99, 2.0, 1.63854),
        (49.2969, 4.039, None),
        (35.6905, 4.3, 1.72151),  # 5
        (75.984, d6, None),
        (36.7093, 3.858, 1.6516),
        (-142.8056, 0.374, None),
        (23.8535, 3.431, 1.6516),
        (74.4075, 3.666, None),  # 10
        (-158.9446, 6.245, 1.80518),
        (19.0457, 4.813, None),
        (79.6154, 4.503, 1.63636),
        (-41.3063, d14, None),  # 14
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
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_g1"] = focal_length(build(table[0:6]))
out["f_g2"] = focal_length(build(table[6:14]))
out["f_g3"] = focal_length(build(table[6:8]))
out["f_g4"] = focal_length(build(table[8:10]))
out["f_g5"] = focal_length(build(table[12:14]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
