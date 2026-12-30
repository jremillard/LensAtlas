"""Zoom lens, 12 elements, 1 to 7.6 mm, f/1.6 to 2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d17, d25
    1: (0.14, 2.35, 0.92, 0.621594),
    2: (1.42, 1.07, 0.35, 1.191822),
    3: (2.27, 0.22, 0.92, 0.633085),
}


def rows(d5, d10, d17, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (6.8611, 0.1692, 1.80518),  # 1
        (3.2097, 0.7692, 1.51633),
        (-11.0028, 0.0308, None),
        (2.5538, 0.4308, 1.62299),
        (7.3232, d5, None),  # 5
        (4.0056, 0.1077, 1.66672),
        (0.9276, 0.5221, None),
        (-1.2549, 0.1077, 1.6968),
        (1.2472, 0.3077, 1.84666),
        (41.2629, d10, None),  # 10
        (0.0, 0.18, None),
        (6.8217, 0.2923, 1.58313),
        (-4.5509, 0.0231, None),
        (2.3838, 0.4154, 1.51633),
        (-5.3625, 0.0665, None),  # 15
        (-3.1734, 0.1077, 1.80518),
        (-9.9678, d17, None),
        (4.8954, 0.1077, 1.84666),
        (1.8346, 0.0562, None),
        (2.3837, 0.3385, 1.65844),  # 20
        (-4.5052, 0.0231, None),
        (2.7343, 0.2308, 1.51633),
        (14.0812, 0.7692, None),
        (0.0, 0.9231, 1.51633),
        (0.0, d25, None),  # 25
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
