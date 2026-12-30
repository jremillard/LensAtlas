"""Projection system with an image inside, 19 lenses, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.2  # no value depends on it

POSITIONS = {  # d25, d34, d38, d40
    1: (8.115, 5.884, 15.291, 480.0),
    2: (8.273, 5.965, 15.052, 391.8),
    3: (8.083, 5.745, 15.462, 642.0),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    14: (-0.27032, 0.0, -1.7122e-06, 0.0, -4.8307e-08, 0.0, -7.1105e-11, 0.0, 0.0),
    15: (29.96503, 0.0, -8.6712e-06, 0.0, -1.3308e-07, 0.0, 8.4508e-11, 0.0, -2.4377e-12),
    26: (-0.95615, 0.0, -3.9178e-05, 0.0, 7.6436e-09, 0.0, 1.152e-11, 0.0, 0.0),
    27: (0.0, 0.0, -2.1634e-05, 0.0, -3.2354e-09, 0.0, 1.1096e-11, 0.0, 0.0),
    39: (-7.25487, -0.00069132, 2.5862e-05, -1.0797e-06, 1.5706e-09, 5.0312e-10, -1.0505e-12, 0.0, 0.0),
    40: (0.0, -0.00034974, -2.1343e-06, 1.4598e-07, -2.0408e-09, 2.6928e-11, -6.6259e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d25, d34, d38, d40):
    """Surfaces 1 to 40: radius, thickness, index."""
    return [
        (INF, 25.91, 1.5168),  # 1
        (INF, 1.0, None),
        (29.517, 5.484, 1.85896),
        (88.151, 2.995, None),
        (136.74, 4.657, 1.43875),  # 5
        (-61.857, 0.1, None),
        (42.641, 7.5, 1.497),
        (-26.561, 1.2, 1.8),
        (16.317, 8.0, 1.497),
        (-112.659, 0.1, None),  # 10
        (20.906, 3.4, 1.48749),
        (69.731, 15.0, None),
        (INF, 4.179, None),
        (31.133, 3.0, 1.6968),
        (83.429, 8.069, None),  # 15
        (-14.78, 1.5, 1.72825),
        (377.281, 14.442, None),
        (-58.42, 7.5, 1.834),
        (-30.367, 0.1, None),
        (142.253, 7.5, 1.883),  # 20
        (-104.736, 25.0, None),
        (INF, 66.0, None),
        (INF, 26.0, None),
        (-123.931, 5.0, 1.84666),
        (-66.416, d25, None),  # 25
        (16.158, 5.0, 1.50941),
        (29.789, 6.0, None),
        (95.399, 5.551, 1.497),
        (-606.104, 0.1, None),
        (29.587, 14.0, 1.497),  # 30
        (-313.33, 0.1, None),
        (17.316, 11.5, 1.618),
        (-79.552, 1.2, 1.84666),
        (23.158, d34, None),
        (82.794, 3.798, 1.65412),  # 35
        (165.981, 6.555, None),
        (-11.715, 2.0, 1.72),
        (-23.25, d38, None),
        (-25.679, 2.771, 1.50941),
        (88.427, d40, None),  # 40
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10802389B2/example-5")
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
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
