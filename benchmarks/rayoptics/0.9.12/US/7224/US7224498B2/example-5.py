"""Zoom lens, 8 elements, 40.865 to 45.272 mm, f/2.76 to 2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d19
    1: (15.464, 7.212, 11.417372),
    2: (2.995, 6.493, 13.34746),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.400013, 9.5079e-07, 1.68737e-09, 4.47396e-12),
    15: (0.876396, 3.13488e-05, -1.51977e-07, -2.91064e-09),
    17: (26.2273, 2.37193e-05, -3.86405e-07, 8.19581e-09),
}  # fmt: skip


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (130.605, 2.5, 1.7495),  # 1
        (33.212, 6.47, None),
        (35.003, 2.58, 1.76182),
        (59.804, d4, None),
        (28.208, 5.89, 1.6968),  # 5
        (-197.406, 0.2, None),
        (22.569, 5.37, 1.60311),
        (35.091, 1.12, None),
        (-117.824, 6.47, 1.78472),
        (21.814, 1.53, None),  # 10
        (0.0, 2.69, None),
        (20.782, 2.65, 1.48749),
        (-110.116, d13, None),
        (-56.57, 2.29, 1.58306),
        (-20.425, 2.27, None),  # 15
        (-12.595, 4.7, 1.49171),
        (-44.903, 0.0, None),
        (0.0, 0.7, 1.51633),
        (0.0, d19, None),  # 19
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
print(json.dumps(out))
