"""Zoom projection lens, 13 elements, 159.65 to 319.29 mm, f/4.4 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d23, d26
    1: (9.32, 58.28, 0.0, 15.097755),
    2: (19.9, 32.75, 14.95, 15.099154),
    3: (27.89, 2.61, 37.1, 15.093422),
}


def rows(d5, d12, d23, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (83.617, 3.8, 1.80518),  # 1
        (54.046, 11.41, 1.62299),
        (283.981, 0.2, None),
        (168.453, 4.9, 1.6968),
        (1159.321, d5, None),  # 5
        (-249.459, 2.5, 1.51742),
        (50.468, 9.64, None),
        (-117.377, 2.3, 1.70154),
        (47.474, 7.08, 1.84666),
        (125.548, 4.0, None),  # 10
        (149.451, 4.0, 1.84666),
        (763.468, d12, None),
        (0.0, 1.0, None),
        (147.072, 9.58, 1.713),
        (-81.613, 0.59, None),  # 15
        (-72.946, 2.91, 1.51742),
        (-229.214, 13.07, None),
        (-137.061, 3.16, 1.69895),
        (127.637, 1.09, None),
        (180.635, 8.94, 1.618),  # 20
        (-113.258, 0.2, None),
        (464.756, 3.92, 1.6968),
        (-1255.577, d23, None),
        (0.0, 201.5, None),
        (140.0, 13.5, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
