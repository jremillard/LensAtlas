"""Zoom lens, 14 elements, 1 to 7.6 mm, f/1.2 to 1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.16, 3.25, 0.37, 0.363503),
    2: (2.1, 0.78, 0.9, 0.360902),
    3: (3.21, 0.45, 0.12, 0.362381),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (14.1, 0.21, 1.80518),  # 1
        (4.869, 0.79, 1.60311),
        (-11.992, 0.02, None),
        (3.964, 0.45, 1.6968),
        (10.483, d5, None),  # 5
        (20.812, 0.11, 1.7725),
        (1.637, 0.44, None),
        (-2.01, 0.1, 1.6968),
        (2.01, 0.29, 1.84666),
        (-61.022, d10, None),  # 10
        (-3.437, 0.12, 1.6968),
        (-30.932, d12, None),
        (14.757, 0.51, 1.60311),
        (-2.751, 0.11, None),
        (0.0, 0.22, None),  # 15
        (3.135, 0.58, 1.63854),
        (-6.674, 0.18, None),
        (-2.863, 0.15, 1.80518),
        (21.463, 0.02, None),
        (2.267, 0.59, 1.65844),  # 20
        (-20.198, 1.09, None),
        (86.919, 0.09, 1.834),
        (1.367, 0.15, None),
        (4.744, 0.3, 1.51633),
        (-2.775, 0.02, None),  # 25
        (1.553, 0.38, 1.62299),
        (48.438, 0.56, None),
        (0.0, 0.67, 1.51633),
        (0.0, d29, None),  # 29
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
