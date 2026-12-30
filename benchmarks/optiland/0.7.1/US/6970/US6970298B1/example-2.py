"""Zoom lens, 8 elements, 5.99 to 20.1 mm, f/2.88 to 5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d12, d14, d18
    1: (24.49, 4.76, 5.92, 0.489308),
    2: (7.19, 3.78, 14.71, 0.497252),
    3: (2.55, 4.0, 22.31, 0.502536),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.09983, 3.44778e-05, -1.09453e-06, -1.35822e-09, -5.58071e-11),
    10: (-1.2907, -0.000122161, -5.18865e-06, -1.20943e-07, -6.56441e-10),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (24.965, 1.7, 1.87),  # 1
        (10.628, 2.32, None),
        (57.663, 1.0, 1.882997),
        (8.59, 2.63, None),
        (13.491, 2.5, 1.84666),  # 5
        (57.555, d6, None),
        (INF, 0.8, None),
        (7.853, 2.5, 1.51633),
        (-55.428, 0.62, None),
        (10.26, 3.26, 1.73077),  # 10
        (-11.083, 0.7, 1.72825),
        (5.406, d12, None),
        (28.838, 1.3, 1.48749),
        (-41.508, d14, None),
        (23.5, 1.8, 1.51633),  # 15
        (-46.053, 0.7, None),
        (INF, 1.5, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6970298B1/example-2")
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
