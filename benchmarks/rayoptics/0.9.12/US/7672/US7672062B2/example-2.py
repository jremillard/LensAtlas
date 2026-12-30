"""Zoom projection lens, 15 elements, focal length 1 to 1.64, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d16, d18, d33
    1: (0.0828, 0.984, 0.1774, 0.1958, -5.50382e-05),
    2: (0.5495, 0.5966, 0.1706, 0.1234, -5.39884e-05),
    3: (0.9772, 0.2493, 0.1065, 0.107, -5.41321e-05),
}


def rows(d6, d12, d16, d18, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (8.0236, 0.0846, 1.80518),  # 1
        (2.4021, 0.1098, None),
        (2.5188, 0.3442, 1.48749),
        (27.5114, 0.0065, None),
        (3.0105, 0.3037, 1.8061),  # 5
        (-54.5766, d6, None),
        (5.7105, 0.0578, 1.497),
        (1.1335, 0.298, None),
        (-5.8525, 0.0535, 1.497),
        (0.9863, 0.0846, None),  # 10
        (1.0456, 0.1485, 1.7725),
        (2.1641, d12, None),
        (-1.912, 0.0369, 1.5168),
        (1.2238, 0.42, None),
        (3.2026, 0.0616, 1.834),  # 15
        (-13.2687, d16, None),
        (3.9876, 0.0963, 1.64769),
        (-5.6819, d18, None),
        (0.0, 1.1919, None),
        (-12.0023, 0.063, 1.804),  # 20
        (2.4821, 0.0341, None),
        (2.6795, 0.167, 1.497),
        (-2.6795, 0.0065, None),
        (4.6806, 0.2531, 1.497),
        (-1.3691, 0.055, None),  # 25
        (-1.2992, 0.0518, 1.80518),
        (-2.563, 0.0065, None),
        (8.4831, 0.1586, 1.497),
        (-3.2931, 0.3159, None),
        (3.7703, 0.1177, 1.48749),  # 30
        (-22.0184, 0.4553, None),
        (0.0, 2.18, 1.68893),
        (0.0, d33, None),  # 33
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
