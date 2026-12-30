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
    1: (0.85, 38.2, 8.82, 8.77),
    2: (44.18, 3.47, 16.55, 20.99),
    3: (49.91, 1.2, 34.39, 11.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (-1.09031, 0.000108342, 6.99887e-07, -7.78486e-09, 1.86703e-10),
    23: (-21.0152, 0.000123185, -8.02678e-07, -2.02761e-08, 5.82125e-10),
}  # fmt: skip


def rows(d6, d14, d22, d25):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (82.667, 1.85, 1.89676),  # 1
        (41.996, 0.8, 1.69591),
        (48.425, 5.6, 1.48749),
        (-3887.949, 0.1, None),
        (43.929, 4.6, 1.6968),  # 5
        (162.379, d6, None),
        (45.933, 1.2, 1.883),
        (9.395, 3.36, None),
        (75.336, 1.05, 1.883),
        (15.0, 3.23, None),  # 10
        (-28.519, 0.8, 1.7725),
        (-99.236, 0.1, None),
        (24.349, 2.3, 1.94595),
        (317.987, d14, None),
        (INF, 0.55, None),  # 15
        (9.395, 3.14, 1.8061),
        (17.087, 0.5, None),
        (10.979, 1.05, 1.84666),
        (8.282, 0.8, None),
        (15.851, 0.5, 2.0033),  # 20
        (6.746, 2.71, 1.65844),
        (-61.246, d22, None),
        (26.781, 2.73, 1.6779),
        (-20.359, 0.6, 1.69895),
        (5032.491, d25, None),  # 25
        (INF, 0.75, 1.51633),
        (INF, 0.5, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8228614B2/example-3")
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
