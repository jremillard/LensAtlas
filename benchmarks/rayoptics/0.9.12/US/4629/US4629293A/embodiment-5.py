"""Zoom lens, 15 elements, 8 to 64 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.4  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (2.7425, 30.7735, 1.3562, 20.000135),
    2: (20.171, 9.034, 5.667, 20.000144),
    3: (29.717, 3.799, 1.357, 19.999656),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (82.6128, 1.87, 1.80518),  # 1
        (43.6256, 12.7, 1.617),
        (-330.9077, 0.15, None),
        (37.4317, 7.1, 1.617),
        (103.1788, d5, None),  # 5
        (97.954, 0.7, 1.6516),
        (12.8674, 5.5, None),
        (-22.9442, 0.7, 1.62041),
        (14.4737, 2.7, 1.78472),
        (37.168, d10, None),  # 10
        (-14.3232, 1.2, 1.6968),
        (-29.5067, d12, None),
        (-91.9797, 3.2, 1.54814),
        (-21.7629, 0.1, None),
        (60.5159, 3.2, 1.54814),  # 15
        (-49.6982, 5.0, None),
        (0.0, 2.0, None),
        (59.0473, 3.4, 1.51112),
        (-128.2891, 2.3, None),
        (-20.0949, 2.0, 1.80518),  # 20
        (-47.3582, 0.1, None),
        (64.5174, 3.0, 1.51633),
        (-43.1117, 2.69, None),
        (49.3303, 2.33, 1.80518),
        (17.6141, 4.0, None),  # 25
        (79.8356, 4.7, 1.48749),
        (-32.9791, 0.1, None),
        (21.3622, 5.1, 1.48749),
        (-34.3817, d29, None),  # 29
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
