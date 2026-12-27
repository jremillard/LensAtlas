"""US10656398B2/example-7: zoom lens, 18 elements, 12.24 to 97.997 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20

POSITIONS = {  # focal length, F-number, d5, d13, d15, d17, d25, d28, d34
    1: (12.24, 4.1, 0.7, 23.701, 4.378, 6.704, 1.673, 9.584, 15.855),
    2: (34.999, 4.1, 21.635, 5.487, 3.975, 3.674, 6.627, 4.63, 30.685),
    3: (97.997, 4.1, 45.583, 0.6, 4.775, 1.5, 8.657, 2.6, 45.797),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 9.0571e-06, -2.5119e-08, -1.0955e-11, 1.8281e-13),
    7: (0.0, -9.118e-06, -1.274e-07, 9.9066e-10, -1.7797e-11),
    14: (0.0, 7.7091e-06, -2.6934e-08, -7.1452e-10, 1.6988e-12),
    15: (0.0, 2.7663e-05, -1.529e-07, -1.393e-11, 1.951e-12),
    16: (0.0, 2.8308e-05, -1.118e-07, 9.449e-10, 1.9475e-12),
    17: (0.0, 6.6121e-06, 2.6583e-08, 1.3915e-10, 0.0),
    18: (0.0, -2.9127e-05, -7.2962e-09, -3.0029e-11, 0.0),
    19: (0.0, 1.4828e-05, -4.2284e-08, 4.3046e-11, 0.0),
    28: (0.0, -6.0112e-06, 5.0241e-08, -8.5341e-10, 5.8265e-12),
}  # fmt: skip


def rows(d5, d13, d15, d17, d25, d28, d34):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (74.026, 1.6, (1.85478, 24.8)),  # 1
        (54.444, 7.7, (1.497, 81.61)),
        (434.271, 0.122, None),
        (53.485, 6.2, (1.497, 81.61)),
        (204.026, d5, None),  # 5
        (500.0, 1.0, (1.8208, 42.71)),
        (12.067, 6.947, None),
        (-30.851, 0.9, (1.7725, 49.6)),
        (34.123, 0.1, None),
        (27.807, 5.329, (1.85478, 24.8)),  # 10
        (-24.708, 0.34, None),
        (-21.398, 0.9, (1.804, 46.58)),
        (-197.1, d13, None),
        (28.511, 3.87, (1.51633, 64.14)),
        (-31.125, d15, None),  # 15
        (-20.915, 0.85, (1.6935, 53.18)),
        (86.262, d17, None),
        (41.049, 5.001, (1.497, 81.61)),
        (-21.73, 1.224, None),
        (INF, 1.224, None),  # 20: stop
        (65.714, 0.7, (1.85478, 24.8)),
        (18.822, 4.7, (1.60562, 43.7)),
        (621.557, 0.2, None),
        (26.757, 6.147, (1.497, 81.61)),
        (-32.278, d25, None),  # 25
        (1077.672, 0.7, (1.883, 40.76)),
        (11.823, 2.592, (1.85478, 24.8)),
        (28.076, d28, None),
        (34.332, 1.0, (1.90366, 31.32)),
        (17.49, 0.5, None),  # 30
        (18.559, 6.625, (1.58267, 46.42)),
        (-14.499, 0.0, None),
        (-14.499, 1.0, (1.883, 40.76)),
        (-44.403, d34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10656398B2/example-7")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
