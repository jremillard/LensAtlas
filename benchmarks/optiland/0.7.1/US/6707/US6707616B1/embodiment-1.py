"""Lens with mirror for 157 nm wafer scanners, NA 0.65, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1576  # um
STOP = 33
EPD = 1.0  # no value depends on it
DISTANCE = 20.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -3.66339e-09, 4.57313e-14, 2.05872e-17, 1.84274e-22),
    7: (0.0, 8.46545e-10, -1.16191e-13, -1.99473e-17, -3.41653e-22),
    9: (0.0, -9.76158e-09, -4.15843e-14, 1.62351e-17, 4.11877e-22),
    10: (0.0, -1.33118e-08, -3.46654e-13, -7.81223e-18, -3.42202e-22),
    14: (0.0, -1.33118e-08, -3.46654e-13, -7.81223e-18, -3.42202e-22),
    15: (0.0, -9.76158e-09, -4.15843e-14, 1.62351e-17, 4.11877e-22),
    17: (0.0, 8.46545e-10, -1.16191e-13, -1.99473e-17, -3.41653e-22),
    19: (0.0, -3.66339e-09, 4.57313e-14, 2.05872e-17, 1.84274e-22),
    22: (0.0, 7.57965e-09, -1.01485e-13, 4.96639e-18, 1.12498e-23),
    24: (0.0, 7.51565e-09, 3.47171e-13, -2.22122e-17, 4.14382e-22),
    26: (0.0, 3.30921e-09, -4.96173e-13, 6.42966e-17, -2.15905e-21),
    27: (0.0, -7.72938e-09, -2.92091e-13, 4.55626e-18, -1.59769e-22),
    30: (0.0, 1.21898e-08, -2.03227e-13, 8.38252e-18, -1.32361e-22),
    37: (0.0, 1.0088e-07, 4.64133e-12, -2.76297e-15, 1.86151e-19),
    39: (0.0, -2.12613e-08, -2.22172e-11, 1.3773e-14, -1.24632e-18),
    40: (0.0, -4.32337e-08, -7.41893e-12, 4.88072e-15, 1.12316e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 10.0, 1.56),  # 1
    (INF, 95.0, None),
    (INF, -147.362588, "mirror"),
    (-429.08398, -30.0, 1.56),
    (-745.13029, -1.333333, None),  # 5
    (-322.16303, -40.0, 1.56),
    (-1467.70271, -167.804804, None),
    (-1453.48942, -30.0, 1.56),
    (-499.97211, -270.398999, None),
    (169.56369, -24.634368, 1.56),  # 10
    (1553.82168, -29.845669, None),
    (270.33617, 29.845669, "mirror"),
    (1553.82168, 24.634368, 1.56),
    (169.56369, 270.398999, None),
    (-499.97211, 30.0, 1.56),  # 15
    (-1453.48942, 167.804804, None),
    (-1467.70271, 40.0, 1.56),
    (-322.16303, 1.333333, None),
    (-745.13029, 30.0, 1.56),
    (-429.08398, 367.362588, None),  # 20
    (251.44318, 56.0, 1.56),
    (331.45187, 0.1, None),
    (242.35691, 64.0, 1.56),
    (-435.60082, 41.312455, None),
    (-383.72254, 35.2, 1.56),  # 25
    (234.88821, 351.340242, None),
    (-368.9681, 35.2, 1.56),
    (-213.21187, 0.1, None),
    (222.152, 38.2144, 1.56),
    (644.25611, 105.254071, None),  # 30
    (344.34732, 34.0, 1.56),
    (670.73134, 14.613691, None),
    (INF, 22.968043, None),
    (194.20796, 25.0, 1.56),
    (1066.41016, 39.793405, None),  # 35
    (269.58088, 47.757164, 1.56),
    (-250.46386, 1.15177, None),
    (-252.91748, 20.0, 1.56),
    (-5180.17804, 0.684288, None),
    (115.59157, 52.925003, 1.56),  # 40
    (-306.38001, 5.00094, None),  # 41
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6707616B1/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))
