"""Zoom lens, 24 elements, 9.3 to 118 mm, f/1.6 to 1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.47  # no value depends on it

POSITIONS = {  # d8, d15, d18, d40
    1: (0.6, 44.39, 5.24, 3.767023),
    2: (44.14, 2.71, 3.38, 3.753855),
}


def rows(d8, d15, d18, d40):
    """Surfaces 1 to 40: radius (0 is flat), thickness, index."""
    return [
        (-2337.7, 2.5, 1.80518),  # 1
        (107.51, 3.84, None),
        (330.35, 8.4, 1.43387),
        (-123.7, 0.15, None),
        (181.98, 8.36, 1.497),  # 5
        (-158.76, 0.15, None),
        (52.34, 10.76, 1.6968),
        (237.88, d8, None),
        (61.1, 1.0, 1.883),
        (18.77, 3.8, None),  # 10
        (-63.98, 0.8, 1.804),
        (82.33, 3.76, None),
        (-16.14, 0.8, 1.7725),
        (307.48, 3.2, 1.92286),
        (-28.88, d15, None),  # 15
        (-26.2, 0.9, 1.7725),
        (29.28, 3.7, 1.80518),
        (-786.13, d18, None),
        (-160.22, 3.88, 1.58144),
        (-35.7, 0.15, None),  # 20
        (82.0, 10.11, 1.56732),
        (-21.9, 1.2, 1.883),
        (-73.59, 14.87, None),
        (65.4, 9.55, 1.51112),
        (-57.48, 0.15, None),  # 25
        (-1739.44, 1.2, 1.883),
        (37.25, 10.97, 1.50048),
        (-64.96, 0.15, None),
        (10851.0, 1.2, 1.834),
        (32.11, 9.89, 1.48749),  # 30
        (-87.01, 0.15, None),
        (38.76, 9.25, 1.48749),
        (-121.0, 5.0, None),
        (3000.0, 1.5, 1.48749),
        (24.3, 5.0, 1.72825),  # 35
        (22.0, 8.5, 1.48749),
        (0.0, 5.0, None),
        (0.0, 30.0, 1.60342),
        (0.0, 20.0, 1.51633),
        (0.0, d40, None),  # 40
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
