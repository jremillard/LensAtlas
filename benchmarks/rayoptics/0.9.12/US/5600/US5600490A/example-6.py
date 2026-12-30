"""Zoom projection lens, 12 elements, 159.81 to 319.62 mm, f/4.4 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d21, d22, d24
    1: (7.76, 68.28, 0.0, 201.5, 15.06003),
    2: (15.16, 41.42, 19.46, 201.5, 15.05365),
    3: (21.51, 11.18, 43.35, 201.5, 15.07726),
}


def rows(d5, d10, d21, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (90.117, 4.1, 1.80518),  # 1
        (56.547, 14.32, 1.62299),
        (376.107, 0.2, None),
        (131.232, 7.5, 1.60311),
        (5907.166, d5, None),  # 5
        (-266.996, 2.5, 1.51742),
        (48.093, 12.2, None),
        (-114.06, 2.3, 1.65844),
        (45.038, 8.46, 1.80518),
        (258.949, d10, None),  # 10
        (0.0, 1.0, None),
        (151.424, 9.11, 1.713),
        (-85.221, 0.93, None),
        (-72.101, 2.95, 1.51742),
        (-206.083, 11.81, None),  # 15
        (-117.89, 3.22, 1.69895),
        (148.782, 0.9, None),
        (208.642, 9.21, 1.618),
        (-98.681, 0.2, None),
        (-651.299, 3.98, 1.6968),  # 20
        (-222.928, d21, None),
        (0.0, d22, None),
        (140.0, 13.5, 1.51633),
        (0.0, d24, None),  # 24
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
