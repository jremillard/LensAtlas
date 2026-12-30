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
    1: (0.43, 24.0, 7.73, 10.63, 0.01600762),
    2: (14.83, 9.59, 4.42, 13.94, 0.01936329),
    3: (20.95, 3.48, 8.16, 10.2, 0.03903271),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 5.67e-06, -3.85e-09, -9.66e-12, 3.01e-14),
    10: (0.0, -1.06e-05, -2.85e-07, -1.96e-10, 1.44e-10),
    11: (0.0, 6.56e-05, -1.43e-07, -3.97e-10, 1.44e-10),
    14: (0.0, -3.9e-05, 0.0, 0.0, 0.0),
    16: (0.0, -4.38e-05, 0.0, 0.0, 0.0),
    17: (0.0, 4.57e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d13, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (25.42, 1.71, 1.805),  # 1
        (17.95, 6.86, 1.589),
        (-151.99, d3, None),
        (21.02, 1.14, 1.834),
        (9.27, 3.92, None),  # 5
        (-12.32, 1.14, 1.697),
        (11.69, 3.29, 1.847),
        (INF, d8, None),
        (INF, 0.57, None),
        (15.08, 4.29, 1.589),  # 10
        (-21.86, 4.01, None),
        (-24.16, 1.14, 1.847),
        (83.03, d13, None),
        (20.59, 1.14, 1.586),
        (11.41, 1.82, None),  # 15
        (13.6, 6.43, 1.492),
        (-13.41, d17, None),
        (INF, 8.29, 1.517),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5671062A/example-1")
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
