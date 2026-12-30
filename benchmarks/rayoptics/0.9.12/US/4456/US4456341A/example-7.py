"""Zoom lens, 13 elements, 71 to 149.16 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d23
    1: (1.51, 26.19, 11.27, 42.86997),
    2: (20.73, 15.15, 3.09, 42.871495),
    3: (31.84, 1.75, 5.38, 42.88115),
}


def rows(d5, d10, d13, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (79.25, 2.4, 1.80518),  # 1
        (48.51, 7.03, 1.60311),
        (3483.41, 0.15, None),
        (123.65, 3.5, 1.51633),
        (2492.65, d5, None),  # 5
        (-129.96, 1.5, 1.72),
        (45.85, 2.7, None),
        (-53.47, 1.5, 1.63854),
        (39.32, 3.3, 1.80518),
        (-580.02, d10, None),  # 10
        (113.26, 5.1, 1.50137),
        (-29.21, 1.5, 1.80518),
        (-49.62, d13, None),
        (33.94, 4.0, 1.48749),
        (115.37, 0.15, None),  # 15
        (41.25, 2.6, 1.48749),
        (70.98, 0.74, None),
        (191.63, 1.6, 1.80518),
        (90.32, 20.86, None),
        (105.08, 3.3, 1.51118),  # 20
        (-127.65, 13.73, None),
        (-20.8, 2.0, 1.63854),
        (-44.53, d23, None),  # 23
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
