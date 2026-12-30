"""Zoom lens, 13 elements, 1 to 5.52 mm, f/1.25 to 1.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d26
    1: (0.2589, 2.7421, 1.655, 0.4584, 0.875816),
    2: (1.7667, 1.2343, 0.8987, 1.2146, 0.875835),
    3: (2.4152, 0.5858, 0.1426, 1.9708, 0.87575),
}


def rows(d5, d10, d11, d16, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (16.1923, 0.2171, 1.80518),  # 1
        (5.1674, 0.6936, 1.51633),
        (-8.8452, 0.0181, None),
        (3.2259, 0.3559, 1.63854),
        (7.8033, d5, None),  # 5
        (-10.838, 0.1206, 1.7859),
        (1.81, 0.3607, None),
        (-3.2322, 0.1086, 1.60311),
        (1.9383, 0.38, 1.84666),
        (18.3253, d10, None),  # 10
        (0.0, d11, None),
        (8.0362, 0.4463, 1.65844),
        (-3.3229, 0.0181, None),
        (3.3031, 0.6152, 1.65844),
        (-2.694, 0.1206, 1.84666),  # 15
        (32.6153, d16, None),
        (-1.9274, 0.1206, 1.51633),
        (12.216, 0.8974, None),
        (8.6309, 0.4222, 1.65844),
        (-2.7877, 0.0181, None),  # 20
        (2.4131, 0.1206, 1.84666),
        (1.4212, 0.1435, None),
        (2.2034, 0.4584, 1.6968),
        (-6.8488, 0.2413, None),
        (0.0, 0.6634, 1.51633),  # 25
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
