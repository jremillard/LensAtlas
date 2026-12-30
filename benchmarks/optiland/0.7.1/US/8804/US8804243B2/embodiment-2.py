"""Zoom lens, 15 elements, 1 to 13.33 mm, f/1.86 to 3.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d13, d19, d21, d29
    1: (0.235, 5.654, 1.704, 0.719, 0.265185),
    2: (3.472, 2.417, 0.737, 1.686, 0.266444),
    3: (5.419, 0.47, 1.348, 1.075, 0.269458),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 0.000620808, -9.08694e-06, -5.73246e-08, 1.71902e-08),
    9: (0.0, -0.00851912, 0.015974, -0.00484542, 0.0),
    10: (0.0, -0.0192596, 0.0207121, 0.00846565, -0.00648639),
    15: (0.0, -0.0035168, 0.000643804, 0.0, 0.0),
    16: (0.0, -0.000614335, 0.00115427, -7.87652e-05, -3.70779e-06),
    20: (0.0, -0.00620378, 0.00231708, 0.0, 0.0),
    21: (0.0, 0.0109055, -0.00239663, 0.00276459, -0.000705716),
    22: (0.0, 0.00682382, 0.0156736, 0.0, 0.0),
    23: (0.0, -0.0375023, 0.0301747, -0.0108127, 0.00478843),
    24: (0.0, -0.023677, 0.00285354, -0.00102162, 4.95336e-05),
    25: (0.0, 0.049059, -0.00371387, 0.000403228, 0.000177149),
    27: (0.0, 0.0526944, -0.0210062, 0.0170493, -0.00617171),
}  # fmt: skip


def rows(d8, d13, d19, d21, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (-20.1326, 0.302, 2.001),  # 1
        (15.6357, 0.625, None),
        (11.2793, 1.199, 1.497),
        (-10.8387, 0.309, 1.90366),
        (33.5544, 0.853, 1.72916),  # 5
        (-9.7737, 0.05, None),
        (7.1221, 0.903, 1.85135),
        (-30.716, d8, None),
        (-33.5544, 0.218, 1.88202),
        (2.1367, 0.518, None),  # 10
        (-2.469, 0.151, 1.883),
        (3.1687, 0.529, 1.94595),
        (-8.2975, d13, None),
        (INF, 0.52, None),
        (3.7919, 0.814, 1.88202),  # 15
        (-7.7437, 0.177, None),
        (4.6539, 0.76, 1.48749),
        (-4.368, 0.151, 2.0006),
        (3.7534, d19, None),
        (3.0015, 0.697, 1.55332),  # 20
        (-4.3077, d21, None),
        (-3.0864, 0.235, 1.88202),
        (2.7088, 0.47, None),
        (2.1139, 1.579, 1.55332),
        (-2.1499, 0.327, None),  # 25
        (-16.7772, 0.649, 1.68893),
        (-4.2346, 0.319, None),
        (INF, 0.567, 1.5168),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8804243B2/embodiment-2")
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
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
