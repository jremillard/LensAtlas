"""Zoom projection lens, 13 elements, 160.08 to 320.19 mm, f/4.4 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d23, d26
    1: (5.78, 66.38, 2.0, 14.097964),
    2: (16.29, 39.12, 18.75, 13.658413),
    3: (24.32, 7.4, 42.44, 13.818822),
}


def rows(d5, d12, d23, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (89.248, 3.9, 1.69895),  # 1
        (48.948, 17.2, 1.62299),
        (-2309.665, 0.2, None),
        (135.823, 3.5, 1.51633),
        (172.599, d5, None),  # 5
        (-314.523, 2.6, 1.51742),
        (59.396, 9.2, None),
        (-123.252, 2.4, 1.70154),
        (44.224, 6.65, 1.84666),
        (87.87, 5.95, None),  # 10
        (132.016, 4.5, 1.84666),
        (910.264, d12, None),
        (0.0, 1.0, None),
        (120.444, 9.85, 1.72),
        (-88.869, 0.3, None),  # 15
        (-83.335, 2.9, 1.62004),
        (-169.996, 13.75, None),
        (-100.065, 3.2, 1.6727),
        (122.33, 1.63, None),
        (219.947, 8.1, 1.60311),  # 20
        (-118.258, 0.2, None),
        (-597.368, 4.3, 1.6968),
        (-187.434, d23, None),
        (0.0, 201.5, None),
        (140.077, 13.5, 1.51633),  # 25
        (96193.094, d26, None),  # 26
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
