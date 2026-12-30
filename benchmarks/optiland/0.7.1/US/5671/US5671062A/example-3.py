"""Video zoom lens with plastic lenses, 9 elements, 10 to 60 mm, f/2.1 to f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.5  # no value depends on it

POSITIONS = {  # d3, d8, d13, d17, d19
    1: (0.91, 23.39, 8.88, 9.93, 0.038291),
    2: (15.98, 8.32, 5.32, 13.49, 0.06040421),
    3: (23.45, 0.86, 9.17, 9.64, 0.09192412),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 4.46e-06, -4.04e-09, 4.99e-12, -9.2e-15),
    10: (0.0, -1.14e-05, -3.19e-07, 4.4e-09, 2.38e-10),
    11: (0.0, 6.03e-05, -1.47e-07, 2.22e-09, 3.17e-10),
    14: (0.0, -8.74e-06, 0.0, 0.0, 0.0),
    16: (0.0, -6.97e-05, 0.0, 0.0, 0.0),
    17: (0.0, 0.000106, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d13, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (27.61, 1.71, 1.805),  # 1
        (19.45, 6.86, 1.589),
        (-153.09, d3, None),
        (33.16, 1.14, 1.834),
        (10.68, 3.92, None),  # 5
        (-13.1, 1.14, 1.697),
        (14.09, 3.29, 1.847),
        (-106.24, d8, None),
        (INF, 0.57, None),
        (14.31, 4.29, 1.589),  # 10
        (-26.27, 5.35, None),
        (-23.19, 1.14, 1.847),
        (35.08, d13, None),
        (13.56, 1.14, 1.689),
        (10.51, 0.14, None),  # 15
        (10.35, 6.43, 1.492),
        (-15.26, d17, None),
        (INF, 8.29, 1.517),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5671062A/example-3")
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
