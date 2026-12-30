"""Zoom lens, 6 elements, 10 to 20 mm, f/4.8 to 9.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.5  # no value depends on it

POSITIONS = {  # d5, d10, d12, d14
    1: (8.919, 1.44, 8.162, 1.15987),
    2: (4.819, 3.349, 10.353, 1.159938),
    3: (1.0, 1.522, 16.029, 1.159778),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -0.00026933, -4.1289e-06, 4.8726e-07),
}  # fmt: skip


def rows(d5, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (58.2042, 1.0, 1.7725),  # 1
        (6.6201, 3.1178, None),
        (7.7987, 1.9, 1.64769),
        (10.9759, 1.7347, None),
        (INF, d5, None),  # 5
        (21.9653, 2.6, 1.717),
        (-17.6967, 0.2, None),
        (8.1321, 4.5186, 1.56732),
        (-10.0748, 2.3355, 1.80518),
        (7.3687, d10, None),  # 10
        (37.4844, 1.9, 1.60342),
        (-29.8221, d12, None),
        (INF, 0.6, 1.51633),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270863A/embodiment-5")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
