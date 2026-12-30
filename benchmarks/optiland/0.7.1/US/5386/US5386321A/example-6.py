"""Zoom lens, 5 elements, 39.2 to 78 mm, f/4 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (16.9499, 6.593823),
    2: (8.7882, 23.286084),
    3: (3.0002, 46.847163),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (6.3085, 4.0364e-05, -7.3843e-08, 1.2057e-08, -7.8879e-11),
    8: (-0.0032, -3.327e-05, -9.9132e-08, -2.4353e-09, 7.7832e-13),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (32.482, 2.0, 1.49216),  # 1
        (27.315, 6.053, None),
        (77.1868, 1.6, 1.64769),
        (21.366, 7.01, 1.47069),
        (-14.2345, 1.0, None),  # 5
        (INF, d6, None),
        (-43.1827, 3.5, 1.49216),
        (-23.4296, 5.561, None),
        (-11.7187, 1.9, 1.48749),
        (-871.4262, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5386321A/example-6")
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
