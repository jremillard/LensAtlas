"""Projection system with a curved mirror, 16 lenses, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.21  # no value depends on it
DISTANCE = 9.4  # of the object

POSITIONS = {  # d23, d27, d29, d33, d34
    1: (2.148, 10.547, 4.445, 113.625, -600.0),
    2: (0.541, 11.204, 5.114, 113.905, -476.336),
    3: (4.637, 9.495, 3.5, 113.133, -969.054),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    12: (10.8601, 2.366e-05, -4.2016e-08, 4.0629e-11, -1.583e-12, 0.0, 0.0),
    28: (0.0, -2.8133e-05, 2.8535e-08, -1.4118e-12, -5.491e-15, 0.0, 0.0),
    29: (0.0, -3.3294e-05, 3.8307e-08, -1.934e-11, 5.867e-15, 0.0, 0.0),
    32: (3.286, 9.2013e-06, 1.2095e-08, -2.1197e-11, 1.4603e-14, -4.031e-18, 0.0),
    33: (-1.0, -1.7505e-06, 8.416e-09, -3.3971e-12, -5.7594e-15, 6.8674e-18, -2.702e-21),
    34: (-1.0, -2.486e-08, 1.141e-11, -1.3441e-14, 2.918e-18, -3.4938e-22, 1.623e-26),
}  # fmt: skip


def rows(d23, d27, d29, d33, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (0.0, 27.908, 1.51633),  # 1
        (0.0, 0.0, None),
        (32.799, 9.8, 1.497),
        (-125.875, 0.2, None),
        (33.199, 7.2, 1.497),  # 5
        (-279.426, 0.2, None),
        (64.435, 8.0, 1.51633),
        (-28.94, 1.2, 1.90366),
        (73.268, 0.2, None),
        (21.61, 6.7, 1.51633),  # 10
        (-26.005, 1.6, 1.8322),
        (48.53, 1.0, None),
        (26.267, 6.4, 1.54814),
        (-26.267, 0.1, None),
        (-54.604, 1.2, 1.7859),  # 15
        (29.08, 6.251, None),
        (0.0, 6.1, None),
        (182.921, 4.6, 1.76182),
        (-36.035, 2.435, None),
        (71.17, 1.4, 1.79952),  # 20
        (40.859, 26.025, None),
        (48.777, 9.0, 1.58913),
        (628.17, d23, None),
        (161.53, 7.0, 1.744),
        (-137.069, 2.5, None),  # 25
        (-123.922, 2.5, 1.80518),
        (1354.514, d27, None),
        (-130.621, 3.5, 1.53116),
        (198.616, d29, None),
        (-63.407, 2.8, 1.80518),  # 30
        (1650.129, 12.324, None),
        (-73.95, 3.5, 1.53116),
        (193.169, d33, None),
        (-61.972, d34, "mirror"),  # 34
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
lens = build(table, distance=DISTANCE)
out["m_1"] = abs(magnification(lens))
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["m_2"] = abs(magnification(lens))
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = abs(magnification(lens))
print(json.dumps(out))
