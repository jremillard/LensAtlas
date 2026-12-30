"""Zoom lens, 12 elements, 6.25 to 16.49 mm, f/2.85 to 4.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.31  # no value depends on it

POSITIONS = {  # d8, d17, d21, d27
    1: (16.944, 1.974, 2.945, 1.999135),
    2: (5.84, 11.027, 2.285, 2.000986),
    3: (2.034, 18.46, 1.808, 2.000983),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -0.00014967124, -2.544778e-06, -2.4656283e-08, -1.6296314e-10, -3.1062252e-11),
    16: (0.0, -0.00069818716, 1.1453855e-05, 1.8839051e-06, -1.7295598e-08, 0.0),
    17: (0.0, -0.00010187125, 1.8855516e-05, 1.1203563e-06, 1.3935124e-08, 0.0),
    20: (0.0, -7.6968006e-05, -7.581839e-06, 1.2331731e-06, -6.7091373e-08, 1.5156774e-09),
    21: (0.0, 0.00025926412, -1.3520791e-05, 1.6356402e-06, -7.9696221e-08, 1.6296689e-09),
}  # fmt: skip


def rows(d8, d17, d21, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (46.95, 0.9, 1.58913),  # 1
        (7.098, 2.764, None),
        (INF, 10.5, 1.84666),
        (INF, 0.652, None),
        (-66.639, 0.7, 1.6968),  # 5
        (9.369, 0.01, 1.514),
        (9.369, 1.875, 1.834),
        (156.211, d8, None),
        (INF, 0.0, None),
        (9.697, 1.597, 1.6968),  # 10
        (29.446, 0.213, None),
        (11.869, 2.354, 1.6968),
        (-26.453, 0.01, 1.514),
        (-26.453, 1.153, 1.71736),
        (9.677, 0.751, None),  # 15
        (-22.251, 1.5, 1.53048),
        (-11.317, d17, None),
        (-13.899, 0.8, 1.58144),
        (50.362, 0.436, None),
        (14.525, 3.418, 1.53048),  # 20
        (-10.353, d21, None),
        (161.285, 0.8, 1.48749),
        (32.008, 3.308, None),
        (INF, 1.54, 1.54426),
        (INF, 0.904, None),  # 25
        (INF, 0.5, 1.5168),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7489450B2/example-3")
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
