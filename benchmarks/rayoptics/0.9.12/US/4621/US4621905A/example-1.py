"""Zoom lens, 14 elements, 1 to 5.7 mm, f/1.2 to 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d31
    1: (0.1815, 2.5904, 0.3592, 0.893506),
    2: (1.931, 0.6226, 0.5776, 0.89488),
    3: (2.658, 0.3084, 0.1648, 0.898052),
}


def rows(d5, d10, d12, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (14.892, 0.23, 1.80518),  # 1
        (4.692, 0.92, 1.60311),
        (-11.615, 0.02, None),
        (3.641, 0.51, 1.6968),
        (10.977, d5, None),  # 5
        (10.296, 0.11, 1.7725),
        (1.602, 0.44, None),
        (-2.011, 0.11, 1.735),
        (2.012, 0.36, 1.84666),
        (-36.378, d10, None),  # 10
        (-2.501, 0.11, 1.6968),
        (-31.827, d12, None),
        (7.239, 0.48, 1.713),
        (-2.911, 0.02, None),
        (0.0, 0.68, 1.51633),  # 15
        (0.0, 0.55, None),
        (0.0, 0.23, None),
        (5.153, 0.34, 1.717),
        (-16.432, 0.32, None),
        (-2.012, 0.11, 1.84666),  # 20
        (-4.057, 0.02, None),
        (2.052, 0.44, 1.6968),
        (9.61, 0.93, None),
        (4.314, 0.13, 1.80518),
        (1.301, 0.3, None),  # 25
        (-18.306, 0.28, 1.51633),
        (-2.838, 0.02, None),
        (1.749, 0.48, 1.6485),
        (-6.271, 0.23, None),
        (0.0, 0.63, 1.51633),  # 30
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
