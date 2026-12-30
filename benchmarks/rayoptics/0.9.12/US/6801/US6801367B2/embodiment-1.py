"""Zoom projection lens, 1.3 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it
DISTANCE = 75.45  # of the object

POSITIONS = {  # d6, d10, d12, d15, d17
    1: (0.478, 0.363, 0.36, 0.205, 0.244),
    2: (0.382, 0.311, 0.229, 0.341, 0.387),
    3: (0.331, 0.306, 0.039, 0.39, 0.585),
}


def rows(d6, d10, d12, d15, d17):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (2.138, 0.241, 1.51633),  # 1
        (-9.327, 0.005, None),
        (2.208, 0.049, 1.56384),
        (0.726, 0.341, None),
        (-1.252, 0.043, 1.70154),  # 5
        (2.066, d6, None),
        (-6.567, 0.151, 1.804),
        (-1.404, 0.005, None),
        (1.295, 0.169, 1.804),
        (9.921, d10, None),  # 10
        (-12.408, 0.039, 1.48749),
        (1.623, d12, None),
        (1.415, 0.029, 1.834),
        (0.652, 0.21, 1.713),
        (-3.283, d15, None),  # 15
        (1.644, 0.029, 1.80518),
        (0.916, d17, None),
        (-0.655, 0.042, 1.84666),
        (2.955, 0.235, 1.62041),
        (-0.974, 0.006, None),  # 20
        (19.189, 0.188, 1.713),
        (-1.392, 0.005, None),
        (1.936, 0.18, 1.84666),
        (-16.786, 0.313, None),
        (0.0, 0.979, 1.5168),  # 25
        (0.0, 0.009020216, None),  # 26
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["m_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["m_2"] = magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = magnification(lens)
print(json.dumps(out))
