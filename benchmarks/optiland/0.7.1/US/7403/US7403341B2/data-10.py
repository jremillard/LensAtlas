"""US7403341B2/data-10: zoom lens, 4 elements, 5.62 to 16.279 mm, f/3.38 to 5.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d4, d8
    1: (5.62, 3.38, 12.68, 7.83),
    2: (9.998, 4.32, 5.2, 11.24),
    3: (16.279, 5.69, 1.5, 16.18),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.024, 8.7924e-04, 1.70698e-06, 2.25859e-09, 1.19042e-08),
    6: (-0.033, -8.00844e-05, 2.50122e-06, 6.74718e-06, -7.28132e-07),
    8: (0.0, 3.04106e-03, 3.34496e-04, -2.4511e-05, 8.04457e-06),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 12: radius, thickness, (index, Abbe number)."""
    return [
        (922.031, 1.05, (1.8061, 40.92)),  # 1
        (4.095, 1.17, None),
        (6.921, 1.7, (2.00069, 25.46)),
        (17.3, d4, None),
        (INF, -0.5, None),  # 5
        (3.828, 3.19, (1.497, 81.61)),
        (-6.086, 1.67, (1.68893, 31.07)),
        (-50.863, d8, None),
        (INF, 0.76, (1.54771, 62.84)),
        (INF, 0.5, None),  # 10
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.6, None),  # 12: stop
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7403341B2/data-10")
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
