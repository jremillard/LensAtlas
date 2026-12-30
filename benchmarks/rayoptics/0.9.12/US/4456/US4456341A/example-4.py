"""Zoom lens, 13 elements, 71 to 149.16 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d23
    1: (1.76, 25.13, 11.27, 37.787923),
    2: (20.98, 14.09, 3.09, 37.785183),
    3: (32.09, 0.69, 5.38, 37.7874),
}


def rows(d5, d10, d13, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (120.96, 3.5, 1.53113),  # 1
        (-1101.36, 0.15, None),
        (92.29, 2.0, 1.80518),
        (53.74, 5.8, 1.6425),
        (635.68, d5, None),  # 5
        (-189.11, 1.5, 1.6968),
        (40.83, 4.46, None),
        (-49.76, 1.5, 1.51633),
        (45.43, 3.3, 1.80518),
        (341.04, d10, None),  # 10
        (123.52, 5.1, 1.50137),
        (-30.68, 1.5, 1.80518),
        (-50.03, d13, None),
        (31.46, 3.8, 1.49831),
        (156.08, 0.15, None),  # 15
        (39.71, 2.5, 1.49831),
        (78.7, 1.72, None),
        (246.09, 1.5, 1.80518),
        (79.68, 38.64, None),
        (-17.49, 1.6, 1.66672),  # 20
        (-35.84, 0.15, None),
        (98.5, 3.3, 1.59551),
        (-99.39, d23, None),  # 23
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
