"""Projection zoom lens with an image inside, 20 elements, 3.39 to 3.56 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 26  # not given in the patent
EPD = 0.17  # no value depends on it

POSITIONS = {  # d12, d22, d25, d34, d38
    1: (21.19, 7.46, 20.07, 1.06, 0.001691864),
    2: (21.14, 4.2, 21.63, 2.82, 0.0004181292),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-2.709528815, 0.003798058773, -6.885504302e-05, -1.883278153e-05, 1.211295421e-06, 9.500958301e-09, -3.05457384e-09, 5.319277527e-11, 3.613140687e-12, -1.240364172e-13, -1.935834994e-15, 1.235989682e-16, 4.486735675e-20, -6.54018212e-20, 4.615195558e-22, 1.794154872e-23, -2.065205685e-25, -2.008986071e-27, 2.922379376e-29),
    2: (-5.04323905, 0.003194791672, -0.0002670595465, 0.0002234185033, -5.691406223e-05, 8.154037985e-06, -8.302890529e-07, 6.578053012e-08, -4.030125829e-09, 1.79475089e-10, -5.394196916e-12, 1.038318003e-13, -1.490207551e-15, 2.785268301e-17, -3.627412044e-19, -6.393256552e-21, 1.841316176e-22, 1.321934672e-24, -4.391912806e-26),
    5: (0.0, 0.0, -3.041992e-05, 0.0, 1.143113269e-07, 0.0, -5.780496564e-11, 0.0, -2.991543445e-15, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    19: (-115.5295623, -0.000515784099, 0.001612437825, -0.0005021268496, 2.20523509e-05, 9.917393534e-06, -1.23987527e-06, -7.895196405e-08, 1.679931662e-08, 3.188332036e-10, -1.170277295e-10, -5.715036768e-13, 4.704578557e-13, -1.651093693e-16, -1.103170758e-15, 2.133567697e-18, 1.405676145e-18, -2.22411763e-21, -7.543520107e-22),
    20: (2.841492782, -0.0009136325157, 0.0003351193462, -0.0001124837898, -2.501751078e-05, 8.618526637e-06, 1.775393491e-07, -2.263592487e-07, 5.559284588e-09, 3.327540172e-09, -1.582519501e-10, -2.801186344e-11, 1.734127826e-12, 1.343236366e-13, -9.71857233e-15, -3.40977625e-16, 2.767864782e-17, 3.546782701e-19, -3.186518049e-20),
    21: (0.0, 0.0, -1.692451806e-06, 0.0, -2.164713792e-08, 0.0, 7.537988502e-12, 0.0, 2.417331853e-15, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d12, d22, d25, d34, d38):
    """Surfaces 1 to 38: radius, thickness, index."""
    return [
        (-3.9258, 3.1037, 1.53158),  # 1
        (-6.6674, 9.0167, None),
        (84.5054, 1.8402, 1.6968),
        (17.3088, 7.6118, None),
        (55.8371, 1.2407, 1.804),  # 5
        (13.9867, 14.2116, None),
        (-16.1213, 3.9488, 1.59282),
        (-23.3208, 0.1384, None),
        (-200.8834, 5.7152, 1.83481),
        (-49.0318, 1.7248, None),  # 10
        (107.6393, 2.6253, 1.90366),
        (-117.2064, d12, None),
        (48.1259, 9.4978, 1.497),
        (-34.6322, 6.2104, None),
        (20.9019, 6.6271, 1.59282),  # 15
        (-20.6672, 1.3306, 1.80518),
        (20.7742, 7.594, 1.497),
        (-33.2183, 3.8261, None),
        (23.8746, 3.4286, 1.491),
        (36.4478, 25.0914, None),  # 20
        (-42.1535, 12.205, 1.834),
        (-23.7526, d22, None),
        (91.3107, 12.4214, 1.83481),
        (-26.5924, 2.2066, 1.84666),
        (-82.983, d25, None),  # 25
        (39.8212, 6.897, 1.89286),
        (18.0179, 0.8279, None),
        (41.3339, 1.3794, 1.90366),
        (-68.8597, 5.6332, None),
        (-16.9633, 0.69, 1.84666),  # 30
        (22.9259, 13.3373, 1.59282),
        (-25.6607, 4.3219, None),
        (140.1251, 4.8737, 1.497),
        (-27.4746, d34, None),
        (90.2922, 4.9518, 1.89286),  # 35
        (-102.3716, 12.4692, None),
        (INF, 22.2759, 1.51633),
        (INF, d38, None),  # 38
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10295804B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
print(json.dumps(out))
