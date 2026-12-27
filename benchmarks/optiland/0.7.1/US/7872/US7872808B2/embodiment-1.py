"""US7872808B2/embodiment-1: zoom lens, 8 elements, 5.25 to 35.17 mm, f/2.76 to 5.6. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, d3, d7, d13, d15, d17
    1: (5.25, 2.76, 0.66, 23.28, 7.86, 1.37, 2.104471),
    2: (15.61, 3.89, 10.03, 7.27, 12.9, 4.28, 2.118408),
    3: (35.17, 5.6, 18.4, 2.54, 24.2, 4.52, 2.15709),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-14.8383, 2.56363e-07, -1.672e-08, 2.50981e-10, -1.54032e-12),
    4: (0.0, 4.01501e-05, -9.08851e-07, -3.68035e-09, 5.08614e-12),
    5: (-0.105492, -3.1436e-04, 7.05223e-06, 3.60471e-08, -7.80864e-09),
    6: (0.0, -3.72937e-04, 5.73585e-06, 5.14023e-08, -1.63039e-09),
    7: (0.0, -3.3284e-04, 2.2048e-06, 7.67983e-08, -1.71934e-09),
    9: (0.3425, -6.0299e-04, -1.32764e-05, -5.92384e-07, 0.0),
    10: (-16.2065, 1.69106e-04, -1.38644e-06, 0.0, 0.0),
    14: (-6.01479, -3.26847e-04, -2.91859e-06, -1.2131e-08, -2.71496e-09),
    15: (0.0, -7.20398e-04, 2.24396e-06, -1.2451e-08, -2.64574e-09),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (180.261, 2.42, (1.8352, 53)),  # 1
        (-40.168, 0.05, (1.62524, 25.2)),
        (-66.755, d3, None),
        (-192.436, 0.7, (1.975, 39.5)),
        (6.655, 1.72, None),  # 5
        (10.564, 1.76, (2.14352, 17.8)),
        (18.246, d7, None),
        (INF, -0.6, None),  # 8: stop
        (5.875, 1.74, (1.58313, 59.4)),
        (-36.068, 0.1, None),  # 10
        (4.896, 1.03, (1.497, 81.5)),
        (7.344, 0.5, (1.84666, 23.8)),
        (3.659, d13, None),
        (13.943, 1.6, (1.864, 40.6)),
        (51.943, d15, None),  # 15
        (INF, 1.0, (1.51633, 64.1)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7872808B2/embodiment-1")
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
