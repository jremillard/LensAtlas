"""Zoom lens, 7 elements, 25.75 to 72.76 mm, f/4.6 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d10, d14
    1: (14.774, 9.393, 11.347, 7.04),
    2: (10.511, 9.55, 5.519, 25.22),
    3: (8.606, 7.473, 1.099, 57.12),
}


def rows(d2, d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (28.2283, 1.3, 1.71616),  # 1
        (13.7289, d2, None),
        (22.5046, 2.884, 1.57835),
        (127.293, d4, None),
        (0.0, 4.548, None),  # 5
        (-39.3727, 2.342, 1.48914),
        (-20.0532, 0.2, None),
        (37.8954, 5.721, 1.48914),
        (-10.5998, 1.0, 1.76167),
        (-20.0815, d10, None),  # 10
        (-22.7888, 4.513, 1.81265),
        (-16.1794, 4.079, None),
        (-14.4274, 1.3, 1.71616),
        (115.109, d14, None),  # 14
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
out["fg_1"] = focal_length(build(table[0:2]))
out["fg_2"] = focal_length(build(table[2:4]))
out["fg_3"] = focal_length(build(table[5:10]))
out["fg_4"] = focal_length(build(table[10:14]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
