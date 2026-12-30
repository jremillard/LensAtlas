"""Zoom lens, 8 elements, 8.15 to 23.5 mm, f/2.8 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.41  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (14.25, 9.13, -0.01259384),
    2: (6.73, 14.25, -0.008293913),
    3: (2.5, 22.56, -0.001986483),
}


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (14.139, 0.8, 1.83481),  # 1
        (6.043, 1.67, None),
        (-131.962, 0.8, 1.83481),
        (14.533, 0.79, None),
        (10.42, 1.47, 1.80518),  # 5
        (39.581, d6, None),
        (14.089, 1.39, 1.62299),
        (37.641, 0.2, None),
        (13.928, 1.47, 1.651),
        (68.598, 0.1, None),  # 10
        (6.341, 2.66, 1.60729),
        (-60.901, 0.8, 1.72825),
        (4.409, 0.41, None),
        (9.784, 1.47, 1.6727),
        (95.335, d15, None),  # 15
        (0.0, 5.0, 1.51633),
        (0.0, d17, None),  # 17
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
