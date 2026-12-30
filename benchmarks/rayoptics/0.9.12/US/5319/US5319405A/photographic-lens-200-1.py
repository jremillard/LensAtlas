"""Zoom lens, 7 elements, 7.58 to 14.4 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.38  # no value depends on it

POSITIONS = {  # d2, d6, d8, d17
    1: (18.4, 2.15, 1.0, 2.051005),
    2: (8.4, 9.29, 3.86, 2.051276),
    3: (1.82, 18.22, 1.51, 2.051432),
}


def rows(d2, d6, d8, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-45.0, 1.8, 1.6968),  # 1
        (69.73, d2, None),
        (80.0, 3.0, 1.6968),
        (-70.0, 0.2, None),
        (55.0, 3.0, 1.6968),  # 5
        (-71.21, d6, None),
        (-35.0, 1.8, 1.51633),
        (46.41, d8, None),
        (0.0, 1.0, None),
        (7.56, 1.92, 1.7725),  # 10
        (0.0, 1.08, None),
        (-12.96, 1.08, 1.80518),
        (10.8, 0.54, None),
        (18.36, 2.16, 1.834),
        (-9.28, 1.08, None),  # 15
        (0.0, 6.48, 1.51633),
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
