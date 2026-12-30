"""Zoom lens, 12 elements, 1 to 10 mm, f/1.65 to 1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d16, d21, d26
    1: (0.16, 4.36, 4.19, 0.36, 0.7253066),
    2: (2.65, 1.87, 2.42, 2.13, 0.7285918),
    3: (4.3, 0.22, 4.19, 0.36, 0.7357444),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-1.55, -0.001767, -0.0001344, 0.0001869, -4.102e-05),
}  # fmt: skip


def rows(d5, d11, d16, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (8.165, 0.345, 1.84666),  # 1
        (4.862, 1.454, 1.60311),
        (-45.916, 0.036, None),
        (5.564, 0.545, 1.6968),
        (12.817, d5, None),  # 5
        (8.554, 0.163, 1.883),
        (1.59, 0.554, None),
        (-2.6, 0.163, 1.6968),
        (2.396, 0.181, None),
        (2.821, 0.4, 1.84666),  # 10
        (-89.503, d11, None),
        (-18.517, 0.145, 1.60311),
        (2.879, 0.909, None),
        (0.0, 0.272, None),
        (5.932, 0.8, 1.58313),  # 15
        (-3.558, d16, None),
        (-22.271, 0.363, 1.48749),
        (-10.976, 0.027, None),
        (9.225, 0.2, 1.80518),
        (3.168, 1.09, 1.48749),  # 20
        (-5.29, d21, None),
        (4.356, 0.454, 1.48749),
        (98.536, 0.727, None),
        (0.0, 0.454, 1.51633),
        (0.0, 3.636, 1.60342),  # 25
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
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
