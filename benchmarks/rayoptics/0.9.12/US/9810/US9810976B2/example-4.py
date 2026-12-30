"""Projection system with a curved mirror, 15 lenses, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.19  # no value depends on it
DISTANCE = 9.5  # of the object

POSITIONS = {  # d19, d24, d28, d30, d31
    1: (14.163, 7.258, 13.838, 112.362, -501.0),
    2: (15.223, 4.0, 15.762, 112.637, -412.661),
    3: (13.108, 11.119, 11.5, 111.895, -661.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (1.8918, -0.00032189, 1.7484e-06, -4.3348e-09, 0.0, 0.0, 0.0),
    12: (-1.7155, -0.00024569, 2.0775e-06, -8.0954e-09, 1.6529e-11, 0.0, 0.0),
    18: (-1.0, -9e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    19: (-0.5794, -5.2934e-05, 1.0377e-07, -1.8067e-10, 0.0, 0.0, 0.0),
    29: (90.0, -6.9308e-06, 2.1311e-08, -4.1442e-11, 3.8427e-14, -1.672e-17, 0.0),
    30: (0.0, -2.8334e-05, 3.9541e-08, -6.2687e-11, 5.534e-14, -2.6577e-17, 2.7658e-21),
    31: (-0.9858, 1.108e-07, 3.6232e-11, -6.1654e-14, 2.2886e-17, -4.233e-21, 3.0644e-25),
}  # fmt: skip


def rows(d19, d24, d28, d30, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (0.0, 25.91, 1.51633),  # 1
        (0.0, 0.0, None),
        (28.94, 9.6, 1.497),
        (-72.351, 0.2, None),
        (28.008, 7.6, 1.497),  # 5
        (-80.728, 1.2, 1.80518),
        (84.182, 0.2, None),
        (23.162, 10.5, 1.51633),
        (-18.39, 1.2, 1.90366),
        (49.861, 0.2, None),  # 10
        (22.232, 1.4, 1.58913),
        (14.512, 0.5, None),
        (18.701, 4.0, 1.48749),
        (85.78, 2.5, None),
        (0.0, 2.657, None),  # 15
        (26.255, 4.2, 1.84666),
        (-72.326, 2.805, None),
        (-285.961, 1.8, 1.7432),
        (20.094, d19, None),
        (294.948, 3.8, 1.76182),  # 20
        (-185.552, 0.2, None),
        (88.771, 11.7, 1.65412),
        (-32.587, 2.0, 1.80518),
        (-207.713, d24, None),
        (47.462, 11.0, 1.58144),  # 25
        (-286.51, 1.907, None),
        (-162.79, 2.0, 1.80518),
        (86.542, d28, None),
        (278.0, 2.8, 1.53116),
        (32.79, d30, None),  # 30
        (-53.401, d31, "mirror"),  # 31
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
