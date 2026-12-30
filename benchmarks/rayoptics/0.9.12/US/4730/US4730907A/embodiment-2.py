"""Zoom lens, 9 elements, 100 to 186.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (62.07, 7.95, 108.1703),
    2: (26.82, 34.53, 106.6108),
    3: (2.74, 66.09, 107.0347),
}


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (104.173, 4.14, 1.694),  # 1
        (45.889, 20.98, None),
        (-135.296, 3.59, 1.697),
        (-210.1786, 0.28, None),
        (57.556, 6.9, 1.74),  # 5
        (70.641, d6, None),
        (67.193, 9.56, 1.62),
        (-256.466, 6.35, None),
        (60.207, 12.61, 1.62),
        (-126.391, 2.72, 1.722),  # 10
        (-1279.487, 2.99, None),
        (-95.4327, 2.7, 1.834),
        (54.758, 5.52, None),
        (-182.709, 5.96, 1.723),
        (-54.119, d15, None),  # 15
        (-86.957, 4.14, 1.501),
        (-87.15, d17, None),  # 17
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
out["f_g2"] = focal_length(build(table[6:15]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
