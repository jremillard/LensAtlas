"""Zoom lens, 16 elements, 1 to 14.25 mm, f/1.4 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d32
    1: (0.19, 6.88, 0.31, 0.832739),
    2: (5.66, 0.34, 1.38, 0.830046),
    3: (6.5, 0.77, 0.11, 0.841261),
}


def rows(d5, d10, d13, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (21.281, 0.318, 1.80518),  # 1
        (7.5, 1.09, 1.62299),
        (-22.338, 0.022, None),
        (6.806, 0.511, 1.6968),
        (17.451, d5, None),  # 5
        (21.6, 0.147, 1.834),
        (2.143, 0.525, None),
        (-2.507, 0.113, 1.71299),
        (2.507, 0.42, 1.84666),
        (-13.951, d10, None),  # 10
        (-4.723, 0.136, 1.71999),
        (5.239, 0.34, 1.74077),
        (-57.456, d13, None),
        (417.579, 0.306, 1.60311),
        (-6.719, 0.017, None),  # 15
        (-751.176, 0.397, 1.60311),
        (-4.779, 0.113, None),
        (0.0, 0.227, None),
        (4.419, 0.659, 1.60311),
        (-6.396, 0.096, None),  # 20
        (-4.374, 0.17, 1.80518),
        (8.803, 0.017, None),
        (2.575, 0.625, 1.63854),
        (26.985, 1.819, None),
        (-9.851, 0.102, 1.834),  # 25
        (1.816, 0.141, None),
        (9.552, 0.295, 1.51633),
        (-2.76, 0.017, None),
        (1.92, 0.386, 1.57845),
        (-15.005, 0.568, None),  # 30
        (0.0, 0.681, 1.51633),
        (0.0, d32, None),  # 32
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
