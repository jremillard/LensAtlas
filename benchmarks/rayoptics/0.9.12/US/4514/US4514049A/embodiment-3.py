"""Zoom lens for a copying machine, 6 elements, 324.02 to 343.67 mm, f/11.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d7, d9, d13
    1: (12.794, 7.101, 8.481, 11.414, 745.4334),
    2: (10.38, 9.515, 9.515, 10.38, 625.2476),
    3: (9.879, 10.016, 7.932, 11.963, 555.359),
    4: (12.702, 7.193, 5.04, 14.855, 457.8867),
}


def rows(d4, d6, d7, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (119.353, 12.713, 1.60311),  # 1
        (215.135, 20.758, None),
        (-153.704, 4.111, 1.60342),
        (232.473, d4, None),
        (-627.611, 8.2, 1.8155),  # 5
        (-125.154, d6, None),
        (0.0, d7, None),
        (125.154, 8.2, 1.8155),
        (627.611, d9, None),
        (-232.473, 4.111, 1.60342),  # 10
        (153.704, 20.758, None),
        (-215.135, 12.713, 1.60311),
        (-119.353, d13, None),  # 13
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
