"""Zoom lens, 11 elements, 82.3 to 195 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d15, d21
    1: (4.61, 30.9, 12.77, 55.363334),
    2: (38.49, 1.61, 8.17, 55.320084),
}


def rows(d6, d11, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (60.478, 5.65, 1.51633),  # 1
        (127.701, 0.1, None),
        (70.609, 2.3, 1.80518),
        (46.178, 1.79, None),
        (52.891, 7.67, 1.51633),  # 5
        (-726.894, d6, None),
        (-91.33, 1.7, 1.60311),
        (50.301, 3.14, None),
        (-96.401, 1.5, 1.60311),
        (31.589, 3.8, 1.80518),  # 10
        (89.234, d11, None),
        (47.716, 1.6, 1.80518),
        (29.142, 0.85, None),
        (30.02, 6.0, 1.48749),
        (-69.62, d15, None),  # 15
        (32.644, 4.13, 1.48749),
        (66.865, 26.19, None),
        (166.025, 2.8, 1.5231),
        (3473.425, 14.65, None),
        (-21.112, 1.9, 1.54072),  # 20
        (-29.07, d21, None),  # 21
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
