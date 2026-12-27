"""US8879162B2/example-1: zoom lens, 6 elements, 4.9 to 18.76 mm, f/2.95 to 6.64. Optiland 0.7.1.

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
    1: (4.9, 2.95, 10.85, 2.47, 3.78),
    2: (9.34, 4.17, 4.56, 7.94, 3.28),
    3: (18.76, 6.64, 0.75, 17.9, 3.26),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.3601e-03, -4.6192e-05, 7.502e-07, -4.8879e-09, 0.0),
    2: (-0.026, 3.8234e-04, 5.7961e-05, -3.9982e-06, 0.0, 0.0),
    3: (0.0, -1.1955e-03, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -1.1511e-03, -2.5454e-05, 1.4556e-06, -2.0994e-08, 0.0),
    6: (0.0, -1.5789e-03, -5.2949e-05, 5.5816e-08, -1.2858e-07, 5.3006e-08),
    7: (0.0, 9.3538e-04, -4.6631e-05, 6.2867e-06, 0.0, 0.0),
    12: (0.0, 7.0716e-04, -1.327e-05, 3.9541e-07, -3.9669e-09, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-16.345, 0.93, (1.53071, 55.69)),  # 1
        (5.151, 1.33, None),
        (7.164, 1.44, (1.63493, 23.9)),
        (12.958, d4, None),
        (INF, 0.74, None),  # 5: stop
        (4.125, 1.35, (1.58313, 59.46)),
        (-12.794, 0.1, None),
        (7.081, 1.21, (1.58313, 59.38)),
        (-14.51, 0.4, (1.64769, 33.79)),
        (2.942, d10, None),  # 10
        (-37.664, 1.53, (1.53071, 55.69)),
        (-7.566, d12, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 15
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8879162B2/example-1")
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
