"""Zoom lens, 12 elements, 106.8 to 202.92 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d24
    1: (1.72, 31.01, 197.328596),
    2: (11.85, 18.55, 199.677453),
    3: (17.5, 3.39, 209.199216),
}


def rows(d5, d13, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (127.52, 3.0, 1.80518),  # 1
        (61.21, 8.09, 1.51633),
        (-341.36, 0.2, None),
        (54.33, 6.5, 1.51633),
        (1355.13, d5, None),  # 5
        (536.64, 1.8, 1.6968),
        (31.0, 5.5, None),
        (-127.56, 1.6, 1.6968),
        (62.5, 1.04, None),
        (50.24, 4.86, 1.84666),  # 10
        (-814.75, 6.34, None),
        (-55.6, 1.8, 1.6968),
        (-164.52, d13, None),
        (0.0, 1.0, None),
        (157.91, 6.24, 1.51633),  # 15
        (-109.09, 4.69, None),
        (-40.36, 2.0, 1.834),
        (-48.53, 26.9, None),
        (-187.9, 2.7, 1.84666),
        (327.82, 1.54, None),  # 20
        (-2060.37, 8.58, 1.51633),
        (-59.27, 0.2, None),
        (203.82, 7.57, 1.51633),
        (-132.46, d24, None),  # 24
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
