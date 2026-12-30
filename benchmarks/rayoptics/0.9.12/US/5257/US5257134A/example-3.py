"""Zoom lens, 13 elements, 217.03 to 310.36 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d28
    1: (3.01, 41.37, 340.9957),
    2: (16.09, 23.52, 345.7577),
    3: (24.83, 2.92, 357.6133),
}


def rows(d5, d13, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (154.69, 6.39, 1.80518),  # 1
        (100.96, 14.5, 1.51633),
        (7210.12, 0.2, None),
        (163.98, 9.2, 1.51633),
        (12842.22, d5, None),  # 5
        (3277.91, 3.59, 1.60311),
        (53.61, 12.18, None),
        (-147.15, 2.99, 1.6968),
        (177.24, 1.88, None),
        (97.41, 10.0, 1.72825),  # 10
        (-1165.87, 26.15, None),
        (-64.07, 15.81, 1.51633),
        (-77.1, d13, None),
        (0.0, 1.91, None),
        (-3240.04, 5.54, 1.51633),  # 15
        (-244.27, 0.2, None),
        (133.83, 8.47, 1.48749),
        (-3292.07, 14.33, None),
        (-140.38, 4.06, 1.66446),
        (-379.99, 41.75, None),  # 20
        (-520.69, 4.23, 1.834),
        (270.93, 5.07, None),
        (8466.96, 9.1, 1.497),
        (-139.75, 0.2, None),
        (441.31, 11.68, 1.48749),  # 25
        (-158.47, 5.0, None),
        (0.0, 15.0, 1.51633),
        (0.0, d28, None),  # 28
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
