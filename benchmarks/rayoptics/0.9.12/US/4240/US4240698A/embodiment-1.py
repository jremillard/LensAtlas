"""Zoom lens, 17 elements, 1 to 7.609 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d11, d14, d34
    1: (0.181, 5.056, 0.296, 1.187127),
    2: (3.613, 1.195, 0.725, 1.187802),
    3: (4.856, 0.381, 0.296, 1.188817),
}


def rows(d6, d11, d14, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (14.263, 0.39, 1.80518),  # 1
        (6.42, 0.481, None),
        (6.884, 1.471, 1.60311),
        (-18.021, 0.013, None),
        (5.693, 0.847, 1.60311),  # 5
        (12.12, d6, None),
        (6.409, 0.13, 1.66672),
        (1.837, 0.64, None),
        (-2.529, 0.13, 1.66672),
        (2.18, 0.462, 1.80518),  # 10
        (37.96, d11, None),
        (-3.071, 0.13, 1.62299),
        (5.456, 0.243, 1.80518),
        (20.375, d14, None),
        (-13.911, 0.335, 1.60311),  # 15
        (-3.312, 0.013, None),
        (10.06, 0.338, 1.60311),
        (-9.495, 0.13, None),
        (0.0, 1.43, 1.51633),
        (0.0, 0.78, None),  # 20
        (2.729, 0.393, 1.62299),
        (16.236, 0.013, None),
        (1.483, 0.542, 1.62299),
        (2.938, 0.233, 1.80518),
        (1.06, 0.847, None),  # 25
        (-1.404, 0.189, 1.80518),
        (5.718, 0.414, 1.65844),
        (-1.994, 0.229, None),
        (24.862, 0.353, 1.60342),
        (-2.808, 0.013, None),  # 30
        (2.852, 0.33, 1.62004),
        (-30.748, 0.156, None),
        (0.0, 0.884, 1.63854),
        (0.0, d34, None),  # 34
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
