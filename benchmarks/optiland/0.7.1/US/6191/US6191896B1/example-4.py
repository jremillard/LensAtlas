"""Zoom lens, 7 elements, 4.05 to 11.9 mm, f/2.8 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.2  # no value depends on it

POSITIONS = {  # d6, d11, d13, d15, d17
    1: (6.87, 0.7, 3.3, 0.8, 2.50185),
    2: (2.44, 1.87, 2.13, 4.0, 2.502193),
    3: (0.8, 3.2, 0.8, 7.48, 2.447397),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, 0.00261456, 7.72134e-05, -2.06081e-05, 1.94947e-06),
}  # fmt: skip


def rows(d6, d11, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (13.762, 1.0, 1.732565),  # 1
        (5.5, 2.75, None),
        (-239.477, 1.77, 1.847),
        (-11.559, 0.86, None),
        (-10.852, 1.0, 1.874563),  # 5
        (10.557, d6, None),
        (15.981, 1.48, 1.487),
        (-7.732, 0.2, None),
        (4.838, 1.46, 1.487),
        (207.458, 0.7, None),  # 10
        (INF, d11, None),
        (-9.91, 1.0, 1.766557),
        (16.192, d13, None),
        (5.846, 1.63, 1.583126),
        (-319.184, d15, None),  # 15
        (INF, 3.0, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6191896B1/example-4")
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
