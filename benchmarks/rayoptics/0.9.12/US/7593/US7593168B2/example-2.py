"""Zoom lens, 12 elements, 5.07 to 24.35 mm, f/3.57 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.25  # no value depends on it

POSITIONS = {  # d8, d13, d16, d19, d22, d24
    1: (0.62, 8.51, 5.15, 1.2, 1.5, 5.43),
    2: (5.37, 3.73, 2.62, 3.76, 2.53, 4.41),
    3: (8.61, 0.5, 2.0, 4.35, 6.41, 0.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 4.61666e-05, 3.32247e-07, 1.87992e-08, 0.0),
    5: (0.0, -8.99513e-05, 3.06688e-07, -7.89909e-09, 5.30177e-11),
    6: (0.0, -5.91189e-05, -1.93342e-07, -5.07913e-09, -3.86942e-11),
    13: (0.0, -0.000632605, 7.92596e-06, -9.82033e-07, 0.0),
    14: (0.0, 0.000581654, 1.58228e-05, 2.52873e-06, 9.05572e-09),
    15: (0.0, 0.000918061, 1.82871e-05, 3.83047e-06, 3.18159e-08),
    23: (0.0, 0.000389094, 5.9422e-06, -4.03564e-07, -3.04291e-08),
    24: (0.0, 0.000472846, 9.87695e-06, -1.19371e-06, 0.0),
}  # fmt: skip


def rows(d8, d13, d16, d19, d22, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (54.253, 0.8, 2.00069),  # 1
        (9.487, 2.94, None),
        (0.0, 11.19, 1.90366),
        (0.0, 0.2, None),
        (101.594, 2.5, 1.58913),  # 5
        (-14.196, 0.1, None),
        (16.032, 2.29, 1.603),
        (-50.375, d8, None),
        (-22.744, 0.5, 1.883),
        (7.719, 0.47, None),  # 10
        (14.464, 2.0, 1.92286),
        (-12.45, 0.5, 1.864),
        (10.203, d13, None),
        (9.712, 1.7, 1.77377),
        (-403.924, 0.9, None),  # 15
        (0.0, d16, None),
        (18.458, 2.42, 1.7725),
        (-6.536, 0.5, 1.84666),
        (-22.819, d19, None),
        (14.335, 2.44, 1.618),  # 20
        (-6.682, 0.48, 1.90366),
        (6.468, d22, None),
        (60.124, 2.57, 1.58913),
        (-7.735, d24, None),
        (0.0, 0.5, 1.51633),  # 25
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.39, None),  # 28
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
