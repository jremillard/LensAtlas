"""Zoom lens, 7 elements, 1 to 2.49 mm, f/2.74 to 4.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d13, d17
    1: (3.01, 0.95, 0.4246785),
    2: (0.97, 2.34, 0.4972649),
    3: (0.54, 3.08, 0.5446411),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.0751656, -0.0280215, 0.00474401, -0.0289948),
    14: (0.0, -0.0153234, 0.0137043, -0.00669772, 0.0),
}  # fmt: skip


def rows(d6, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (2.506, 0.1977, 1.7725),  # 1
        (1.3592, 0.692, None),
        (6.2431, 0.2966, 1.6779),
        (1.2032, 0.2966, None),
        (1.9771, 0.4448, 1.84666),  # 5
        (4.9427, d6, None),
        (INF, 0.0989, None),
        (1.2376, 0.519, 1.834),
        (-5.0046, 0.0321, None),
        (-2.4294, 0.2471, 1.80518),  # 10
        (1.0998, 0.0696, None),
        (2.521, 0.3707, 1.6968),
        (-2.521, d13, None),
        (3.0472, 0.3954, 1.58313),
        (-24.7136, 0.2471, None),  # 15
        (INF, 0.865, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6308011B1/example-15")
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
