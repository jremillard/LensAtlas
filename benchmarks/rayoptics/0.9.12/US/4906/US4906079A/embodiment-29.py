"""Zoom lens, 11 elements, 9 to 27 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.45  # no value depends on it

POSITIONS = {  # d6, d10, d12, d31
    1: (0.719, 0.8, 15.081, 1.016207),
    2: (7.961, 1.717, 6.923, 1.016023),
    3: (13.642, 0.8, 2.158, 1.016139),
}


def rows(d6, d10, d12, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (56.5996, 1.2, 1.84666),  # 1
        (31.9263, 0.14, None),
        (33.1041, 4.5, 1.6968),
        (680.2278, 0.15, None),
        (28.6763, 3.6, 1.6968),  # 5
        (140.14, d6, None),
        (42.008, 0.9, 1.6968),
        (8.9088, 4.0, None),
        (-13.2258, 0.9, 1.6968),
        (41.2699, d10, None),  # 10
        (21.3044, 2.2, 1.84666),
        (-591.7647, d12, None),
        (0.0, 3.5, None),
        (18.6173, 7.3195, 1.834),
        (-58.9205, 0.6, None),  # 15
        (-14.3913, 1.0, 1.84666),
        (-183.9003, 2.8441, None),
        (293.7792, 1.0, 1.84666),
        (23.4601, 0.5, None),
        (61.8945, 3.8, 1.6968),  # 20
        (-17.4002, 0.15, None),
        (23.6654, 4.2, 1.6968),
        (-39.1894, 5.0, None),
        (0.0, 7.9, 1.51633),
        (0.0, 5.1, 1.54771),  # 25
        (0.0, 1.2, 1.51633),
        (0.0, 0.9, None),
        (0.0, 0.7, 1.51633),
        (0.0, 0.31, None),
        (0.0, 0.6, 1.48749),  # 30
        (0.0, d31, None),  # 31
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
