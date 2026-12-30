"""Projection lens, 13 elements, 7.083 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.77, 3.92e-06, -6.11e-09, 7.11e-12, -4.44e-15, 1.53e-18, -2.16e-22),
    2: (-1.16, 1e-05, -9.76e-09, -1.68e-12, -2.83e-15, 5.99e-18, -2.03e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (55.839, 5.482, 1.491756),  # 1
    (19.06, 14.142, None),
    (37.946, 3.099, 1.715493),
    (18.843, 17.834, None),
    (-67.181, 1.6, 1.810563),  # 5
    (24.946, 17.002, None),
    (56.954, 1.6, 1.84666),
    (25.449, 12.454, 1.68904),
    (-85.116, 0.1, None),
    (27.521, 9.639, 1.547657),  # 10
    (-193.818, 1.202, None),
    (24.025, 1.6, 1.804),
    (14.543, 2.503, None),
    (21.834, 3.528, 1.661069),
    (42.652, 5.722, None),  # 15
    (35.315, 4.603, 1.511912),
    (-15.634, 3.089, 1.804),
    (18.084, 7.2, 1.496999),
    (-23.493, 0.1, None),
    (INF, 0.244, None),  # 20
    (36.237, 1.6, 1.834233),
    (16.113, 5.181, 1.496999),
    (-19.48, 21.5, None),
    (INF, 3.0, 1.48749),
    (INF, 0.483, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7944623B2/example-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
