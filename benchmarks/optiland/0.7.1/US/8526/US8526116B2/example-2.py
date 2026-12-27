"""US8526116B2/example-2: zoom lens, 12 elements, 5.04 to 48.69 mm, f/4 to 6.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d8, d14, d15, d20, d23
    1: (5.04, 4.0, 0.3, 13.97, 6.6, 8.45, 0.73),
    2: (14.72, 6.49, 6.33, 7.94, 1.58, 9.57, 4.62),
    3: (48.69, 6.99, 13.97, 0.3, 0.4, 3.88, 11.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -2.7136e-05, -1.35516e-06, 2.99419e-08, -1.39186e-10, -4.46089e-12),
    6: (0.0, 1.89772e-05, -1.103e-06, 1.57845e-08, 1.7905e-10, -7.15821e-12),
    9: (0.0, 1.47502e-05, -8.08548e-06, 0.0, 0.0, 0.0),
    10: (0.0, -4.48141e-04, -2.2411e-05, -5.55792e-07, -9.67179e-08, 0.0),
    16: (0.0, -2.76758e-04, -2.17307e-07, -1.19918e-06, 1.15396e-07, -5.46985e-09),
    17: (0.0, 1.00226e-04, -2.86487e-06, -5.67227e-07, 9.66144e-08, -6.30352e-09),
    20: (0.0, -8.30132e-06, 4.62547e-06, -2.21987e-06, 1.02141e-07, 0.0),
    24: (0.0, -4.17529e-04, 1.93617e-05, -5.5716e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d14, d15, d20, d23):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (-38.491, 0.5, (1.91082, 35.25)),  # 1
        (24.582, 1.47, None),
        (INF, 13.0, (2.001, 29.14)),
        (INF, 0.2, None),
        (26.807, 2.62, (1.4971, 81.56)),  # 5
        (-18.492, 0.2, None),
        (15.124, 1.87, (1.55332, 71.68)),
        (202.717, d8, None),
        (22.779, 0.35, (1.80566, 36.85)),
        (4.742, 3.76, None),  # 10
        (-7.842, 0.77, (1.55023, 73.61)),
        (-70.0, 0.2, None),
        (25.371, 1.04, (1.92286, 20.88)),
        (-34.812, d14, None),
        (INF, d15, None),  # 15: stop
        (6.63, 2.2, (1.58313, 59.38)),
        (-136.608, 2.55, None),
        (25.759, 0.4, (1.91082, 35.25)),
        (4.493, 3.3, (1.4971, 81.56)),
        (-11.799, d20, None),  # 20
        (-15.313, 1.05, (1.58784, 39.29)),
        (-7.675, 0.4, (1.883, 40.76)),
        (37.579, d23, None),
        (14.191, 2.0, (1.52542, 55.78)),
        (-19.31, 0.7, None),  # 25
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8526116B2/example-2")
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
