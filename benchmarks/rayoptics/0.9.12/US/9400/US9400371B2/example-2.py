"""Telephoto lens, 17 elements, 291.95 mm, f/4.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (194.243, 5.2, 1.48749),  # 1
    (1167.575, 1.0, None),
    (70.8, 12.4, 1.43875),
    (-1405.411, 2.0, 1.691),
    (388.125, 28.63, None),  # 5
    (70.749, 2.0, 1.788),
    (39.267, 11.0, 1.43875),
    (412.816, 0.0, None),
    (0.0, 5.01, None),
    (115.99, 6.1, 1.60342),  # 10
    (-153.511, 1.5, 1.83481),
    (146.105, 21.14, None),
    (807.147, 1.8, 1.78472),
    (-307.862, 1.0, 1.64),
    (53.77, 29.86, None),  # 15
    (72.543, 2.8, 1.84666),
    (150.0, 2.4, None),
    (0.0, 1.8, None),
    (66.61, 1.0, 1.84666),
    (28.5, 4.24, 1.51633),  # 20
    (-237.459, 15.51, None),
    (126.318, 3.0, 1.80518),
    (-65.633, 1.0, 1.603),
    (24.0, 3.25, None),
    (-44.111, 1.2, 1.79952),  # 25
    (197.168, 3.5, None),
    (57.692, 3.9, 1.651),
    (-56.296, 10.54, None),
    (0.0, 2.0, None),
    (140.002, 3.0, 1.6727),  # 30
    (600.028, 40.780855, None),  # 31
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
