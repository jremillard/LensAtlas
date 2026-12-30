"""Zoom lens, 14 elements, 1 to 5.506 mm, f/1.25 to 1.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d11, d14, d28
    1: (0.115, 2.466, 0.129, 1.275, 0.393773),
    2: (1.951, 0.629, 1.241, 0.163, 0.39328),
    3: (2.446, 0.134, 0.618, 0.787, 0.394527),
}


def rows(d5, d10, d11, d14, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (10.069, 0.163, 1.80518),  # 1
        (3.532, 0.867, 1.6968),
        (-13.514, 0.015, None),
        (3.633, 0.387, 1.6968),
        (9.107, d5, None),  # 5
        (-31.107, 0.102, 1.7725),
        (1.405, 0.265, None),
        (-1.79, 0.102, 1.6968),
        (1.371, 0.265, 1.84666),
        (29.752, d10, None),  # 10
        (0.0, d11, None),
        (5.942, 0.561, 1.51633),
        (-1.765, 0.102, 1.69895),
        (-2.745, d14, None),
        (5.09, 0.306, 1.744),  # 15
        (-14.084, 0.174, None),
        (-3.224, 0.102, 1.84666),
        (-20.145, 0.015, None),
        (2.467, 0.398, 1.6968),
        (10.575, 1.476, None),  # 20
        (4.184, 0.112, 1.80518),
        (1.381, 0.184, None),
        (41.308, 0.255, 1.51633),
        (-2.295, 0.015, None),
        (1.387, 0.428, 1.72),  # 25
        (10.404, 0.306, None),
        (0.0, 0.561, 1.51633),
        (0.0, d28, None),  # 28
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
