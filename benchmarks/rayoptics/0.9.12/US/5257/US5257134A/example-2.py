"""Zoom lens, 13 elements, 217.1 to 310.45 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d28
    1: (5.47, 41.32, 341.098545),
    2: (19.99, 24.57, 343.400049),
    3: (29.36, 4.53, 354.160233),
}


def rows(d5, d13, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (300.45, 6.39, 1.80518),  # 1
        (152.05, 13.0, 1.51633),
        (-791.66, 0.2, None),
        (129.95, 10.7, 1.51633),
        (7202.78, d5, None),  # 5
        (-497.21, 3.79, 1.60311),
        (54.88, 10.49, None),
        (-165.74, 2.93, 1.71299),
        (195.16, 1.53, None),
        (97.14, 10.0, 1.74077),  # 10
        (-1683.87, 20.73, None),
        (-79.21, 19.64, 1.51633),
        (-93.03, d13, None),
        (0.0, 1.91, None),
        (-709.45, 6.73, 1.48749),  # 15
        (-140.48, 0.2, None),
        (127.5, 9.33, 1.48749),
        (2692.93, 13.5, None),
        (-133.0, 6.22, 1.834),
        (-292.1, 40.0, None),  # 20
        (-386.93, 3.97, 1.834),
        (320.77, 5.42, None),
        (-1312.65, 8.04, 1.497),
        (-139.64, 0.2, None),
        (684.45, 12.01, 1.48749),  # 25
        (-133.31, 5.0, None),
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
