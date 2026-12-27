"""USRE47204E/example-2: zoom lens, 7 elements, 4.73 to 26.99 mm, f/3.39 to 6.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (4.73, 3.39, 16.56, 3.5, 3.16),
    2: (11.0, 5.23, 5.7, 10.91, 2.8),
    3: (26.99, 6.76, 0.6, 28.41, 2.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.79257e-04, 1.25179e-05, 0.0, 0.0),
    4: (0.0, -5.372e-04, 1.54835e-05, -2.17403e-07, -3.45431e-09),
    6: (0.0, -7.19399e-04, -3.58883e-05, 2.19726e-06, 0.0),
    7: (0.0, 4.15763e-04, -3.74428e-05, 3.1929e-06, 0.0),
    12: (0.0, 3.65546e-04, -6.06579e-06, 1.00058e-07, 0.0),
    13: (0.0, -7.96839e-04, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (-379.807, 0.5, (1.72916, 54.68)),  # 1
        (6.21, 1.86, None),
        (12.036, 1.87, (1.63493, 23.9)),
        (29.757, d4, None),
        (INF, -0.1, None),  # 5: stop
        (5.617, 1.48, (1.5588, 62.55)),
        (-21.002, 0.1, None),
        (8.506, 1.75, (1.804, 46.57)),
        (-11.593, 0.4, (1.6668, 33.05)),
        (3.618, d10, None),  # 10
        (-83.333, 1.89, (1.53071, 55.69)),
        (-9.361, d12, None),
        (-75.0, 0.5, (1.53071, 55.69)),
        (-131.563, 0.4, None),
        (INF, 0.3, (1.51633, 64.14)),  # 15
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("USRE47204E/example-2")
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
