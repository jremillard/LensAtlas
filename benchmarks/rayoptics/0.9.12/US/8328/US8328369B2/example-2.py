"""Projection zoom lens, 15 elements, 1 to 1.39 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d11, d16, d20, d27, d32
    1: (1.178, 1.232, 0.015, 0.015, -0.0008525494),
    2: (0.751, 1.14, 0.335, 0.214, -0.003834771),
    3: (0.326, 0.977, 0.875, 0.262, -0.007790092),
}


def rows(d11, d16, d20, d27, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (2.902, 0.333, 1.5182),  # 1
        (1685.53, 0.008, None),
        (2.065, 0.083, 1.6204),
        (1.137, 0.24, None),
        (3.288, 0.072, 1.6204),  # 5
        (1.517, 0.294, None),
        (-2.563, 0.064, 1.8081),
        (2.58, 0.42, None),
        (-3.618, 0.069, 1.5163),
        (19.879, 0.232, 1.7552),  # 10
        (-2.143, d11, None),
        (3.256, 0.18, 1.8061),
        (-9.325, 0.008, None),
        (1.56, 0.064, 1.4875),
        (1.155, 0.774, None),  # 15
        (0.0, d16, None),
        (20.847, 0.098, 1.8052),
        (3.701, 0.041, None),
        (3.078, 0.235, 1.497),
        (-1.783, d20, None),  # 20
        (2.333, 0.057, 1.6968),
        (1.447, 0.265, None),
        (-1.105, 0.057, 1.804),
        (2.6, 0.334, 1.618),
        (-1.539, 0.008, None),  # 25
        (5.41, 0.351, 1.4388),
        (-1.626, d27, None),
        (2.325, 0.257, 1.497),
        (-12.713, 0.522, None),
        (0.0, 2.641, 1.5163),  # 30
        (0.0, 0.113, 1.4875),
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
