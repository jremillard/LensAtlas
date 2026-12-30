"""Projection zoom lens with an image inside, 22 elements, 5.03 to 5.53 mm, f/1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 31  # not given in the patent
EPD = 0.25  # no value depends on it

POSITIONS = {  # d27, d29, d38, d42
    1: (8.53, 34.57, 11.35, 5.427587),
    2: (0.5, 39.72, 14.23, 5.425602),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17
    1: (-2.2613865, 0.00053252094, 2.029739e-05, -1.652327e-06, 2.8815385e-08, 6.2512532e-10, -3.0147165e-11, 1.1126358e-13, 1.3526798e-14, -2.2221722e-16, -1.8949879e-18, 7.4517786e-20, -2.5351522e-22, -8.0272121e-24, 6.6047251e-26, 0.0),
    2: (-8.3647229, 0.00090520282, -0.00016495158, 3.4549338e-05, -4.9051872e-06, 4.8378086e-07, -3.3941644e-08, 1.725928e-09, -6.4350061e-11, 1.7607235e-12, -3.4943546e-14, 4.8920052e-16, -4.5779117e-18, 2.5687584e-20, -6.5340741e-23, 0.0),
    9: (0.0, 2.4960913e-20, -4.7673669e-05, 1.618303e-06, 2.0457961e-07, -1.7912796e-08, -2.1352629e-10, 6.3012028e-11, -9.6550235e-13, -7.3151323e-14, 2.0242145e-15, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 0.0, -3.494355e-05, 2.1648028e-06, 6.1294107e-08, -1.271202e-08, 2.3129984e-10, 2.753534e-11, -9.4071968e-13, -1.8880601e-14, 8.1613578e-16, 0.0, 0.0, 0.0, 0.0, 0.0),
    21: (0.0, -2.0764164e-20, 3.5318163e-05, -1.0575496e-06, -3.2094699e-07, 1.6696584e-08, 1.3220701e-09, -1.0868171e-10, -3.0848016e-12, 3.6838047e-13, 2.592406e-15, -7.0453632e-16, 2.5538834e-18, 7.2724879e-19, -3.8636829e-21, -3.137121e-22),
    22: (0.0, 2.074866e-20, 7.5174011e-05, -3.3944156e-06, -1.806246e-07, 2.0064832e-08, 1.2158935e-10, -5.8116789e-11, 2.2268815e-13, 1.0314975e-13, -6.2465689e-16, -1.0775468e-16, 7.0087156e-19, 5.9690137e-20, -3.0180136e-22, -1.3386739e-23),
}  # fmt: skip


def rows(d27, d29, d38, d42):
    """Surfaces 1 to 42: radius (0 is flat), thickness, index."""
    return [
        (-26.5556, 3.6104, 1.491),  # 1
        (-140.5249, 3.0032, None),
        (70.9448, 2.899, 1.7645),
        (34.7489, 11.042, None),
        (95.6805, 2.0992, 1.834),  # 5
        (24.2804, 12.1933, None),
        (-380.9225, 1.6001, 1.762),
        (32.6549, 10.5328, None),
        (93.6208, 5.0465, 1.491),
        (69.0659, 8.3787, None),  # 10
        (666.5544, 9.841, 1.74077),
        (-110.7857, 1.0004, None),
        (569.9588, 7.1104, 1.72047),
        (-54.8296, 52.5342, None),
        (50.1079, 8.7604, 1.53775),  # 15
        (-59.3329, 1.9619, None),
        (70.042, 12.5563, 1.55352),
        (-29.2118, 2.0438, 1.80518),
        (24.5774, 9.9222, 1.497),
        (-85.6207, 12.7409, None),  # 20
        (-63.3374, 5.9993, 1.491),
        (-46.3944, 1.3031, None),
        (65.0104, 8.0739, 1.84666),
        (-134.183, 81.0194, None),
        (-135.5209, 2.9999, 1.80518),  # 25
        (98.5455, 15.9079, 1.58144),
        (-51.0815, d27, None),
        (89.864, 8.519, 1.79952),
        (-197.1837, d29, None),
        (25.2844, 4.8921, 1.83481),  # 30
        (155.0645, 1.2379, None),
        (243.4932, 1.3965, 1.74),
        (17.7616, 10.7156, None),
        (-21.7589, 2.947, 1.84666),
        (101.9458, 7.6968, 1.53775),  # 35
        (-31.4787, 2.3593, None),
        (259.3644, 6.3063, 1.53775),
        (-33.8771, d38, None),
        (68.0274, 5.5625, 1.89286),
        (-273.9339, 16.0, None),  # 40
        (0.0, 25.0, 1.51633),
        (0.0, d42, None),  # 42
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
print(json.dumps(out))
