"""Zoom lens, 7 elements, 25.75 to 72.81 mm, f/4.6 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (12.647, 12.503, 7.97),
    2: (10.403, 5.318, 30.2),
    3: (7.598, 1.08, 66.05),
}


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (23.8205, 1.3, 1.71616),  # 1
        (11.9916, 7.8, None),
        (34.9306, 3.4, 1.76167),
        (90.1422, d4, None),
        (0.0, 1.641, None),  # 5
        (79.3527, 5.735, 1.48914),
        (-20.3517, 0.25, None),
        (253.018, 5.682, 1.48914),
        (-10.1265, 1.0, 1.76167),
        (-17.6583, d10, None),  # 10
        (-23.6888, 4.666, 1.76167),
        (-15.5713, 2.957, None),
        (-13.8594, 1.3, 1.71616),
        (102.021, d14, None),  # 14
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
out["fg_1"] = focal_length(build(table[0:4]))
out["fg_2"] = focal_length(build(table[5:10]))
out["fg_3"] = focal_length(build(table[10:14]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
