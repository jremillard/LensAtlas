"""Projector zoom lens, 13 elements, 48.1 to 72 mm, f/2.3 to 2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d15, d17, d26
    1: (21.544, 4.129, 18.135, 4.089, 20.99166),
    2: (12.5, 16.081, 12.636, 6.681, 20.95013),
    3: (6.061, 28.769, 4.788, 8.28, 20.9612),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, 5.798e-06, 3.869e-09, 7.96e-12, -7.241e-15),
}  # fmt: skip


def rows(d6, d12, d15, d17, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (97.974, 5.4, 1.74077),  # 1
        (-1205.363, 0.2, None),
        (132.74, 2.0, 1.48749),
        (35.027, 6.6, None),
        (-122.529, 2.0, 1.48749),  # 5
        (67.7, d6, None),
        (60.469, 4.5, 1.72916),
        (-178.267, 0.2, None),
        (42.235, 4.7, 1.72916),
        (-297.9, 2.0, 1.80518),  # 10
        (56.843, 1.7, None),
        (INF, d12, None),
        (-113.024, 3.4, 1.84666),
        (-57.352, 2.0, 1.56883),
        (70.621, d15, None),  # 15
        (-56.844, 2.9, 1.60311),
        (-45.69, d17, None),
        (-30.079, 2.0, 1.84666),
        (-80.276, 10.6, 1.62041),
        (-29.139, 0.2, None),  # 20
        (82.371, 11.7, 1.62041),
        (-105.422, 0.2, None),
        (84.147, 3.3, 1.80518),
        (96.57, 0.0, None),
        (INF, 44.0, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6075653A/lens-table-9")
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
