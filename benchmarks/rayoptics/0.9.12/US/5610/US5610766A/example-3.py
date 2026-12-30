"""Zoom lens, 16 elements, 28.942 to 103.891 mm, f/3.55 to 4.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d27, d31
    1: (1.0, 16.633, 12.245, 3.667, 37.36902),
    2: (12.749, 7.945, 5.788, 10.018, 48.63622),
    3: (25.615, 1.5, 1.0, 15.565, 61.719926),
}


def rows(d5, d14, d21, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (137.4925, 1.6, 1.84666),  # 1
        (64.7318, 5.4542, 1.48749),
        (-197.1783, 0.15, None),
        (39.2445, 3.428, 1.51633),
        (124.4768, d5, None),  # 5
        (69.5475, 1.4, 1.7725),
        (16.6047, 4.6786, None),
        (406.9742, 2.8752, 1.80518),
        (-34.5144, 1.3, 1.804),
        (248.0973, 1.5281, None),  # 10
        (-28.1648, 1.2, 1.6968),
        (65.7744, 0.15, None),
        (41.7365, 1.5147, 1.80518),
        (-960.9249, d14, None),
        (0.0, 0.6, None),  # 15
        (97.6263, 1.68, 1.7725),
        (-73.3863, 0.15, None),
        (38.6793, 1.9948, 1.6968),
        (513.5959, 1.5966, None),
        (-36.9343, 1.2, 1.84666),  # 20
        (-215.5542, d21, None),
        (344.512, 2.1699, 1.48749),
        (-49.4238, 0.15, None),
        (144.5597, 1.8971, 1.6968),
        (-170.981, 0.15, None),  # 25
        (29.7954, 4.3356, 1.80518),
        (22.4853, d27, None),
        (574.0489, 3.0684, 1.60311),
        (-33.7122, 4.5291, None),
        (-20.8075, 1.7, 1.80518),  # 30
        (-30.4814, d31, None),  # 31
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
