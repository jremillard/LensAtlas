"""Projection zoom lens, 5 elements, 22.28 to 24.5 mm, f/2.4 to 2.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d10, d13
    1: (38.96, 23.29, 0.008659133),
    2: (32.35, 24.55, 0.01312688),
    3: (40.13, 23.29, 0.00990689),
    4: (33.53, 24.55, 0.01253231),
}


def rows(d2, d10, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (151.9699, 1.0, 1.67003),  # 1
        (28.8932, d2, None),
        (112.4552, 10.88, 1.67003),
        (-51.2846, 1.55, None),
        (18.5322, 7.44, 1.7725),  # 5
        (26.8465, 5.34, None),
        (-26.2428, 5.12, 1.80809),
        (17.6779, 0.44, None),
        (24.6466, 3.17, 1.834),
        (-21.0161, d10, None),  # 10
        (0.0, 1.05, 1.5168),
        (0.0, 0.69, None),
        (0.0, d13, None),  # 13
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
print(json.dumps(out))
