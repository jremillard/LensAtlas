"""Zoom lens, 12 elements, 1 to 2.85 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d25
    1: (0.18, 1.57, 0.23, 0.605748),
    2: (0.96, 0.79, 0.16, 0.671232),
    3: (1.44, 0.31, 0.23, 0.604759),
}


def rows(d5, d10, d13, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (5.724, 0.2, 1.80518),  # 1
        (3.095, 0.71, 1.51633),
        (-9.21, 0.02, None),
        (3.013, 0.37, 1.63854),
        (11.694, d5, None),  # 5
        (37.832, 0.11, 1.6968),
        (1.249, 0.34, None),
        (-1.592, 0.09, 1.49831),
        (1.612, 0.21, 1.84666),
        (4.836, d10, None),  # 10
        (0.0, 0.28, None),
        (12.531, 0.18, 1.65844),
        (-3.442, d13, None),
        (1.419, 0.32, 1.65844),
        (-5.009, 0.03, None),  # 15
        (-2.802, 0.11, 1.7552),
        (2.602, 0.75, None),
        (6.791, 0.11, 1.80518),
        (1.709, 0.12, None),
        (4.441, 0.32, 1.60311),  # 20
        (-2.288, 0.02, None),
        (1.648, 0.44, 1.6968),
        (-7.174, 0.23, None),
        (0.0, 0.63, 1.51633),
        (0.0, d25, None),  # 25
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
print(json.dumps(out))
