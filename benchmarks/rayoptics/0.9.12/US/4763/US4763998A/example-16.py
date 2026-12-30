"""Zoom lens, 15 elements, 1 to 7.6 mm, f/1.45 to 1.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d28
    1: (0.169, 4.734, 0.467, 0.5950627),
    2: (1.516, 2.812, 1.042, 0.5954996),
    3: (2.454, 0.803, 2.114, 0.5937476),
}


def rows(d5, d10, d15, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (9.0182, 0.2155, 1.80518),  # 1
        (3.6301, 0.7182, 1.60311),
        (-466.7563, 0.0135, None),
        (4.0205, 0.5746, 1.6968),
        (32.3816, d5, None),  # 5
        (0.0, 0.0988, 1.7725),
        (1.6411, 0.4182, None),
        (-2.2175, 0.0898, 1.7725),
        (1.8445, 0.404, 1.84666),
        (-39.4252, d10, None),  # 10
        (29.6558, 0.1257, 1.84666),
        (3.4178, 0.808, 1.6935),
        (-3.4184, 0.0135, None),
        (3.7126, 0.4489, 1.7725),
        (-172.6061, d15, None),  # 15
        (0.0, 0.3477, None),
        (-2.5609, 0.1077, 1.6968),
        (-20.1238, 0.889, None),
        (-12.0853, 0.404, 1.64769),
        (-2.49, 0.655, None),  # 20
        (-15.712, 0.0898, 1.84666),
        (1.8773, 0.1622, None),
        (5.8664, 0.3591, 1.48749),
        (-2.0975, 0.0135, None),
        (1.8748, 0.404, 1.48749),  # 25
        (-9.4738, 0.4489, None),
        (0.0, 0.5387, 1.51633),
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
