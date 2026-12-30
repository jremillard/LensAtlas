"""Projection lens, 11 elements, 10.47 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.52  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -3.73898e-05, -3.89188e-08, -7.88803e-11, 3.53978e-13),
    13: (0.0, 3.43331e-05, 2.1333e-07, -1.29478e-08, 3.25558e-10),
    18: (0.0, -3.59321e-05, -5.87387e-08, 1.08756e-10, -2.44805e-12),
    19: (0.0, 1.6876e-06, 9.00341e-09, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (81.939, 3.0, 1.618),  # 1
    (19.92, 8.0, None),
    (85.0, 3.0, 1.618),
    (26.404, 6.0, None),
    (-546.46, 5.0, 1.72825),  # 5
    (-55.202, 0.7, None),
    (42.166, 4.5, 1.49153),
    (29.003, 19.3, None),
    (232.308, 5.1, 1.62004),
    (-51.248, 2.5, 1.618),  # 10
    (36.607, 1.3, None),
    (27.949, 4.5, 1.49153),
    (-535.292, 14.0, None),
    (INF, 11.5, None),
    (-104.493, 2.0, 1.72825),  # 15
    (51.323, 7.2, 1.497),
    (-20.307, 0.7, None),
    (-47.862, 3.0, 1.49153),
    (-111.889, 1.1, None),
    (157.013, 9.0, 1.497),  # 20
    (-20.701, 5.0, None),
    (INF, 24.0, 1.5168),
    (INF, 13.3, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6188522B1/example-11")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
