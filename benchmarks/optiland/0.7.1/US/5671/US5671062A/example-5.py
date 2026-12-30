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

POSITIONS = {  # d3, d8, d13, d16, d18
    1: (1.38, 23.24, 8.43, 10.17, 0.02789673),
    2: (16.79, 7.84, 5.04, 13.57, 0.02361621),
    3: (24.2, 0.43, 8.62, 9.98, 0.05538502),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.98e-06, -1.46e-09, -1.13e-11, 2.83e-14),
    10: (0.0, 9.15e-06, -2.29e-07, 7.24e-09, 1.85e-10),
    11: (0.0, 6.49e-05, -5.89e-08, 1.92e-09, 3.25e-10),
    14: (0.0, -2.12e-05, 5.24e-08, -2.58e-09, 7.32e-11),
    16: (0.0, 6.8e-05, -1.04e-08, -2.3e-09, 8.6e-11),
}  # fmt: skip


def rows(d3, d8, d13, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (27.55, 1.71, 1.805),  # 1
        (19.33, 6.86, 1.589),
        (-168.61, d3, None),
        (46.68, 1.14, 1.834),
        (11.2, 3.92, None),  # 5
        (-13.16, 1.14, 1.697),
        (15.5, 3.29, 1.847),
        (-68.4, d8, None),
        (INF, 0.57, None),
        (16.28, 4.29, 1.589),  # 10
        (-34.23, 5.38, None),
        (-41.79, 1.14, 1.847),
        (47.63, d13, None),
        (18.43, 1.14, 1.586),
        (10.3, 6.43, 1.589),  # 15
        (-23.21, d16, None),
        (INF, 8.29, 1.517),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5671062A/example-5")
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
