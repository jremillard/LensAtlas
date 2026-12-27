"""US7236307B2/data-1: zoom lens, 9 elements, 6.16 to 23.24 mm, f/2.82 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d16, d18
    1: (6.16, 2.82, 1.2, 11.39, 2.54, 3.63),
    2: (11.33, 3.39, 5.57, 3.59, 6.98, 5.37),
    3: (23.24, 4.8, 15.12, 1.5, 21.05, 2.87),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-150.2774, 8.1548e-05, -3.1435e-07, 2.1764e-10),
    15: (0.0, -7.0627e-04, -3.1089e-05, 1.7763e-06),
    16: (0.0839, -3.1546e-04, -3.1004e-05, 1.1579e-06),
}  # fmt: skip


def rows(d3, d9, d16, d18):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (35.33, 1.5, (1.84666, 23.78)),  # 1
        (25.79, 4.46, (1.6935, 53.21)),
        (INF, d3, None),
        (285.07, 1.2, (1.7725, 49.6)),
        (6.33, 3.41, None),  # 5
        (35.06, 0.8, (1.57135, 52.95)),
        (9.24, 0.14, None),
        (8.12, 2.27, (1.84666, 23.78)),
        (17.43, d9, None),
        (INF, 1.0, None),  # 10: stop
        (7.41, 3.12, (1.883, 40.76)),
        (-24.13, 0.37, None),
        (-11.37, 1.0, (1.80518, 25.42)),
        (7.46, 0.58, None),
        (1039.49, 1.81, (1.6935, 53.21)),  # 15
        (-8.9, d16, None),
        (13.33, 4.32, (1.48749, 70.23)),
        (-34.06, d18, None),
        (INF, 1.2, (1.51633, 64.14)),
        (INF, 1.56, (1.54771, 62.84)),  # 20
        (INF, 0.6, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7236307B2/data-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
