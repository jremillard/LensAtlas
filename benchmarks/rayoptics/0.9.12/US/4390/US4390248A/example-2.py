"""Zoom lens, 16 elements, 36.2 to 102 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d18, d29
    1: (0.996, 16.53, 10.2, 57.50256),
    2: (16.603, 2.926, 8.197, 57.523758),
    3: (23.012, 2.841, 1.873, 57.536503),
}


def rows(d7, d15, d18, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (108.0, 2.8, 1.80518),  # 1
        (46.403, 7.23, 1.6583),
        (147.55, 0.1, None),
        (73.34, 3.79, 1.6968),
        (144.346, 0.1, None),  # 5
        (47.137, 6.63, 1.6968),
        (185.394, d7, None),
        (213.199, 1.6, 1.841),
        (24.125, 1.66, None),
        (40.167, 1.5, 1.816),  # 10
        (18.858, 4.99, None),
        (-200.536, 1.3, 1.6968),
        (43.208, 0.46, None),
        (28.244, 3.71, 1.84666),
        (0.0, d15, None),  # 15
        (-37.304, 0.7, 1.6968),
        (0.0, 1.8, 1.70154),
        (-116.625, d18, None),
        (64.379, 4.27, 1.6968),
        (-64.72, 0.1, None),  # 20
        (28.44, 4.52, 1.54041),
        (-35.429, 1.2, 1.804),
        (9327.53, 6.15, None),
        (-211.726, 2.39, 1.84666),
        (32.627, 2.3, None),  # 25
        (-115.863, 3.03, 1.60311),
        (-28.236, 0.91, None),
        (44.178, 3.3, 1.60311),
        (569.706, d29, None),  # 29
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
