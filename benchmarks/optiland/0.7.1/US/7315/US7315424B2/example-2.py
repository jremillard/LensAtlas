"""Zoom lens, 16 elements, 9.15 to 99.98 mm, f/2.9 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d12, d19, d21, d28, d30
    1: (1.0, 41.86, 3.57, 24.04, 4.0, 4.280502),
    2: (25.16, 17.7, 14.11, 10.46, 7.04, 4.278551),
    3: (41.0, 1.86, 19.01, 8.71, 3.89, 4.28341),
}

ASPHERES = {  # surface: K, A4, A6, A8
    20: (-7.82015, -1.93647e-05, 2.08784e-07, -2.36483e-09),
    28: (-1.58559, 6.3379e-05, -6.19819e-08, -3.59058e-10),
}  # fmt: skip


def rows(d5, d12, d19, d21, d28, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (92.739, 2.2, 1.84666),  # 1
        (47.511, 7.7, 1.51633),
        (-501.575, 0.4, None),
        (43.329, 4.3, 1.6968),
        (150.256, d5, None),  # 5
        (238.653, 1.3, 1.804),
        (12.713, 5.2, None),
        (-47.834, 1.0, 1.804),
        (92.869, 0.4, None),
        (21.69, 4.2, 1.84666),  # 10
        (-63.517, 0.95, 1.83481),
        (34.805, d12, None),
        (INF, 2.86, None),
        (42.754, 2.6, 1.6968),
        (-37.933, 0.5, None),  # 15
        (55.425, 2.5, 1.48749),
        (-38.721, 0.9, 1.63555),
        (-18.542, 0.8, 1.84666),
        (-104.088, d19, None),
        (-33.97, 1.2, 1.58313),  # 20
        (627.516, d21, None),
        (24.892, 4.0, 1.6968),
        (-61.502, 0.2, None),
        (18.234, 5.0, 1.497),
        (-29.501, 0.8, 1.8061),  # 25
        (21.561, 2.0, None),
        (-63.865, 2.1, 1.58313),
        (-33.75, d28, None),
        (INF, 3.5, 1.51633),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7315424B2/example-2")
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
