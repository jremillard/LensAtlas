"""Zoom lens, 13 elements, 1 to 18.778 mm, f/2.87 to 4.46. Optiland 0.7.1.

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

POSITIONS = {  # d7, d13, d14, d19, d21, d24, d26
    1: (0.14, 7.357, 1.348, 0.397, 1.947, 1.526, 0.220326),
    2: (2.292, 3.804, 0.028, 1.903, 1.066, 2.408, 0.218661),
    3: (5.207, 1.447, 0.435, 2.506, 0.54, 2.933, 0.217706),
    4: (6.765, 0.774, 0.134, 2.807, 2.023, 1.45, 0.209106),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.1697, -0.00820141, 0.000128802, -0.00110335, 0.00092558),
    22: (-2.0657, 0.000793996, 0.00281684, -0.00251941, 0.000803339),
}  # fmt: skip


def rows(d7, d13, d14, d19, d21, d24, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (12.315, 0.354, 1.90366),  # 1
        (6.572, 0.981, 1.497),
        (37.374, 0.037, None),
        (14.082, 0.315, 1.603),
        (28.007, 0.037, None),  # 5
        (6.613, 0.563, 1.603),
        (43.947, d7, None),
        (12.329, 0.136, 1.755),
        (1.589, 1.022, None),
        (-6.847, 0.112, 1.755),  # 10
        (4.35, 0.071, None),
        (3.047, 0.418, 1.92286),
        (9.548, d13, None),
        (INF, d14, None),
        (2.723, 0.746, 1.618),  # 15
        (-6.505, 0.173, None),
        (2.177, 0.373, 1.603),
        (10.138, 0.112, 1.8061),
        (1.679, d19, None),
        (-4.663, 0.112, 1.7495),  # 20
        (-6.665, d21, None),
        (3.294, 0.468, 1.58913),
        (-3.997, 0.103, 1.92286),
        (-5.868, d24, None),
        (INF, 0.267, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7692870B2/example-3")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
