"""Zoom lens, 12 elements, 6.18 to 34.918 mm, f/2 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.31  # no value depends on it

POSITIONS = {  # d5, d10, d11, d18, d26
    1: (1.2, 19.62, 7.878, 1.0, 1.453472),
    2: (12.898, 7.922, 5.706, 3.171, 1.454265),
    3: (19.82, 1.0, 1.68, 7.197, 1.454353),
}


def rows(d5, d10, d11, d18, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.2, 1.80518),  # 1
        (56.7851, 2.4, 1.60311),
        (-161.4902, 0.2, None),
        (29.8795, 2.5, 1.72),
        (198.0057, d5, None),  # 5
        (-143.3755, 0.8, 1.834),
        (10.4625, 1.64, None),
        (-24.0267, 0.7, 1.6968),
        (9.7268, 2.6, 1.84666),
        (-196.20001, d10, None),  # 10
        (0.0, d11, None),
        (15.1505, 2.7, 1.70154),
        (-31.1033, 0.15, None),
        (11.409, 2.5, 1.62299),
        (93.5986, 0.64, None),  # 15
        (-20.8467, 0.8, 1.84666),
        (6.8113, 4.0, 1.70154),
        (-22.5291, d18, None),
        (32.614, 1.0, 1.757),
        (6.3891, 0.7, None),  # 20
        (15.254, 2.1, 1.7552),
        (-33.3263, 3.0, None),
        (0.0, 3.5, 1.54771),
        (0.0, 1.0, None),
        (0.0, 0.6, 1.51633),  # 25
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
