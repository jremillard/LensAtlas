"""US8654449B2/embodiment-1: projection lens, 15 elements, 33.96 to 57.87 mm, f/2 to 2.84. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d9, d11, d14, d17, d25, d30
    1: (33.96, 2, 32.87, 25.88, 5.13, 1.61, 1.02, 7.2193),
    2: (45.87, 2.42, 13.46, 18.76, 7.93, 7.12, 19.25, 6.9212),
    3: (57.87, 2.84, 3.56, 5.6, 7.71, 19.05, 30.59, 6.5603),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    3: (0.0, -3.889e-06, -6.121e-09, 5.727e-11, -2.192e-13, 2.08e-16),
    4: (0.0, -9.881e-06, -1.496e-08, 7.921e-11, -3.388e-13, 3.649e-16),
}  # fmt: skip


def rows(d9, d11, d14, d17, d25, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (31.68, 4.0, (1.8052, 25.46)),  # 1
        (22.02, 8.51, None),
        (118.76, 2.5, (1.58315, 59.38)),
        (37.14, 7.99, None),
        (-42.73, 1.8, (1.4875, 70.24)),  # 5
        (138.99, 3.45, (1.8052, 25.42)),
        (-171.36, 2.78, None),
        (-174.68, 3.0, (1.7292, 54.68)),
        (-67.23, d9, None),
        (55.15, 4.35, (1.7292, 54.68)),  # 10
        (207.97, d11, None),
        (53.26, 3.3, (1.8052, 25.42)),
        (225.33, 5.0, None),
        (INF, d14, None),  # 14: stop
        (-437.4, 1.5, (1.6989, 30.13)),  # 15
        (26.6, 5.8, (1.5163, 64.14)),
        (-122.85, d17, None),
        (36.91, 6.25, (1.5163, 64.14)),
        (-57.78, 2.3, (1.6727, 32.17)),
        (29.73, 6.78, None),  # 20
        (-20.4, 1.35, (1.7205, 34.71)),
        (113.12, 8.1, (1.4875, 70.24)),
        (-26.4, 0.5, None),
        (152.66, 8.05, (1.497, 81.54)),
        (-37.56, d25, None),  # 25
        (76.96, 4.6, (1.8081, 22.76)),
        (-484.37, 1.5, None),
        (INF, 39.24, (1.5163, 64.14)),
        (INF, 19.5, (1.8052, 25.43)),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8654449B2/embodiment-1")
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
