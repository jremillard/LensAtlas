"""Zoom lens, 14 elements, 5.15 to 122.4 mm, f/2.86 to 5.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d14, d22, d25
    1: (0.98, 39.76, 8.04, 8.4),
    2: (44.53, 3.31, 17.93, 17.82),
    3: (49.59, 1.2, 37.16, 6.86),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (-0.596143, 3.39451e-05, 4.33416e-07, 2.09148e-09, -7.03921e-12),
    23: (10.6032, -7.45081e-05, 4.32244e-07, -5.54578e-08, 8.44883e-10),
}  # fmt: skip


def rows(d6, d14, d22, d25):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (83.4, 1.85, 1.842),  # 1
        (42.611, 0.64, 1.63555),
        (48.51, 5.0, 1.497),
        (2752.829, 0.1, None),
        (44.458, 4.0, 1.6968),  # 5
        (152.332, d6, None),
        (46.077, 1.2, 1.883),
        (9.519, 3.32, None),
        (40.035, 1.05, 1.883),
        (16.387, 3.26, None),  # 10
        (-28.04, 0.8, 1.7725),
        (6103.356, 0.1, None),
        (24.399, 2.3, 1.92286),
        (1114.216, d14, None),
        (INF, 0.55, None),  # 15
        (9.29, 3.14, 1.8061),
        (16.625, 0.71, None),
        (11.055, 1.05, 1.84666),
        (8.556, 0.59, None),
        (16.393, 0.5, 2.0033),  # 20
        (6.482, 2.71, 1.65844),
        (-49.021, d22, None),
        (26.889, 2.73, 1.6779),
        (-28.503, 0.6, 1.69895),
        (-15317.304, d25, None),  # 25
        (INF, 0.75, 1.51633),
        (INF, 0.5, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8228614B2/example-1")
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
