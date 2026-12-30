"""Projection lens, 13 elements, 1 to 1.2998 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d13, d16, d18, d27
    1: (0.35253, 0.29249, 0.15139, 0.25161, -0.003451693),
    2: (0.21818, 0.23522, 0.28506, 0.30957, -0.003785583),
    3: (0.09516, 0.16985, 0.4503, 0.33272, -0.004168407),
}


def rows(d8, d13, d16, d18, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (1.2446, 0.218, 1.5168),  # 1
        (32.2718, 0.00589, None),
        (4.3266, 0.08018, 1.70154),
        (0.6482, 0.23409, None),
        (-2.3634, 0.05475, 1.497),  # 5
        (0.8952, 0.11344, None),
        (1.04, 0.08605, 1.84666),
        (1.8296, d8, None),
        (19.5211, 0.08769, 1.7433),
        (-2.188, 0.00589, None),  # 10
        (1.6849, 0.0846, 1.713),
        (229.7953, 0.33244, None),
        (0.0, d13, None),
        (-11.4184, 0.10357, 1.66672),
        (-0.5906, 0.04693, 1.84666),  # 15
        (-1.1471, d16, None),
        (1.155, 0.04693, 1.78472),
        (0.7215, d18, None),
        (-0.4696, 0.05475, 1.78472),
        (8.1848, 0.21733, 1.713),  # 20
        (-0.6579, 0.00587, None),
        (-19.4137, 0.08058, 1.62041),
        (-2.7318, 0.00587, None),
        (3.9431, 0.15105, 1.84666),
        (-1.9859, 0.47502, None),  # 25
        (0.0, 0.92418, 1.51633),
        (0.0, d27, None),  # 27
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
out["fg1"] = focal_length(build(table[0:8]))
out["fg2"] = focal_length(build(table[8:12]))
out["fg3"] = focal_length(build(table[13:16]))
out["fg5"] = focal_length(build(table[18:27]))
print(json.dumps(out))
