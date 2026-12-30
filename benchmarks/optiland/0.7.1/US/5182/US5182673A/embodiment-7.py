"""Zoom lens, 8 elements, 36.499 to 101.996 mm, f/2.9 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d17
    1: (29.385, 6.904791),
    2: (11.372, 16.73927),
    3: (0.585, 33.19817),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.182221, -7.870754e-06, -7.371219e-08, 8.003773e-11, -4.319129e-12),
    16: (-0.73049, -1.862161e-05, 8.06408e-08, -1.216524e-09, 3.255338e-12),
}  # fmt: skip


def rows(d4, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-85.138, 0.887, 1.834),  # 1
        (28.026, 0.853, None),
        (29.944, 4.583, 1.84666),
        (169.05, d4, None),
        (18.918, 6.622, 1.48749),  # 5
        (-87.255, 2.089, None),
        (INF, 0.8, None),
        (25.961, 3.318, 1.54814),
        (-49.591, 0.138, None),
        (-41.883, 0.8, 1.84666),  # 10
        (59.536, 5.669, None),
        (INF, 10.795, None),
        (137.981, 7.042, 1.68893),
        (-13.085, 2.279, 1.883),
        (-84.9, 7.786, None),  # 15
        (-12.568, 0.8, 1.497),
        (-36.562, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5182673A/embodiment-7")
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
