"""Zoom lens, 13 elements, 71 to 149.16 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d23
    1: (3.3, 24.92, 11.27, 36.797067),
    2: (22.5, 13.89, 3.09, 36.807603),
    3: (33.62, 0.49, 5.36, 36.813034),
}


def rows(d5, d10, d13, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (120.38, 2.4, 1.80518),  # 1
        (64.11, 6.33, 1.60311),
        (-3415.78, 0.15, None),
        (95.36, 3.5, 1.51633),
        (-1433.03, d5, None),  # 5
        (-169.29, 3.3, 1.84666),
        (-45.63, 1.5, 1.51633),
        (47.12, 3.15, None),
        (-41.79, 1.5, 1.6425),
        (215.27, d10, None),  # 10
        (150.99, 5.1, 1.50137),
        (-27.02, 1.5, 1.80518),
        (-43.37, d13, None),
        (30.67, 3.5, 1.49831),
        (69.77, 0.15, None),  # 15
        (36.01, 2.3, 1.49831),
        (101.37, 0.71, None),
        (194.08, 1.6, 1.80518),
        (86.63, 37.85, None),
        (-16.97, 1.6, 1.66672),  # 20
        (-27.9, 0.15, None),
        (64.08, 3.3, 1.59551),
        (834.12, d23, None),  # 23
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
